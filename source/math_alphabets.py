#!/usr/bin/env python3
"""Encode explicitly declared OMML alphabets as their identical Unicode math symbols.

This targets the exact m:scr/m:sty/symbol combinations present in both FZ 2.4
editions. It does not rename variables, alter prose, change the Markdown/AST,
or rasterize equations. Unknown combinations fail before the package is changed.

Microsoft describes m:scr/m:sty as the mapping to Math Alphanumeric Unicode:
https://learn.microsoft.com/en-us/openspecs/office_standards/ms-oe376/e555991c-eb42-4af8-b206-028eb7ebb6a2

CLI always writes a separate copy. The exported normalize_math_alphabets(path)
function normalizes its given build-stage DOCX in place, using an atomic replace.
"""
from __future__ import annotations
from collections import Counter
from pathlib import Path
import argparse
import hashlib
import json
import os
import shutil
import tempfile
import unicodedata
import zipfile
from lxml import etree

M = 'http://schemas.openxmlformats.org/officeDocument/2006/math'
NS = {'m': M}
VAL = '{' + M + '}val'

# Explicit, reviewed mapping of all and only the combinations in the two editions.
# Letterlike Symbols exceptions (e.g. ℬ, ℰ, ℋ, ℳ, ℛ, ℕ, ℙ) are intentional.
SYMBOLS = {
    ('script', 'p'): {
        'A': '\U0001D49C', 'B': '\u212C', 'C': '\U0001D49E',
        'E': '\u2130', 'F': '\u2131', 'H': '\u210B',
        'K': '\U0001D4A6', 'M': '\u2133', 'O': '\U0001D4AA',
        'R': '\u211B', 'S': '\U0001D4AE', 'V': '\U0001D4B1',
        'X': '\U0001D4B3',
    },
    ('double-struck', 'p'): {
        'E': '\U0001D53C', 'N': '\u2115', 'P': '\u2119',
    },
}


def _base_symbol(text: str, pair: tuple[str, str]) -> str:
    if pair not in SYMBOLS:
        raise ValueError(f'Unsupported OMML alphabet/style combination: {pair!r}')
    mapping = SYMBOLS[pair]
    if text in mapping:
        return text
    reverse = {value: key for key, value in mapping.items()}
    if text in reverse:
        return reverse[text]  # Idempotence with the same declared alphabet.
    raise ValueError(f'Unsupported symbol {text!r} for OMML alphabet/style {pair!r}')


def _declared_pair(run):
    props = run.find('m:rPr', NS)
    if props is None:
        return None
    scripts = props.findall('m:scr', NS)
    if not scripts:
        return None
    styles = props.findall('m:sty', NS)
    if len(scripts) != 1 or len(styles) != 1:
        raise ValueError('Expected exactly one m:scr and one m:sty in styled math run')
    pair = (scripts[0].get(VAL), styles[0].get(VAL))
    if pair not in SYMBOLS:
        raise ValueError(f'Unsupported OMML alphabet/style combination: {pair!r}')
    return pair


def _semantic_signature(root):
    """Keep every unstyled token exact; identify styled tokens by alphabet+base."""
    result = []
    for node in root.xpath('//m:t', namespaces=NS):
        parent = node.getparent()
        pair = _declared_pair(parent) if parent.tag == '{' + M + '}r' else None
        text = node.text or ''
        result.append((pair, _base_symbol(text, pair) if pair else text))
    return result


def normalize_math_alphabets(path: str | Path) -> dict:
    path = Path(path)
    changed = Counter()
    encountered = Counter()
    reordered = 0
    checked_math_objects = 0
    records = []
    for pair, mapping in SYMBOLS.items():
        for base, glyph in mapping.items():
            if unicodedata.normalize('NFKC', glyph) != base:
                raise AssertionError(f'Bad mapping: {pair!r} {base!r} -> {glyph!r}')
    with zipfile.ZipFile(path, 'r') as zin:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename.startswith('word/') and info.filename.endswith('.xml'):
                root = etree.fromstring(data)
                before = _semantic_signature(root)
                count_before = len(root.xpath('//m:oMath', namespaces=NS))
                checked_math_objects += count_before
                touched = False
                for run in root.xpath('//m:r[m:rPr/m:scr]', namespaces=NS):
                    pair = _declared_pair(run)
                    texts = run.findall('m:t', NS)
                    if len(texts) != 1:
                        raise ValueError('Expected exactly one m:t in styled math run')
                    text_node = texts[0]
                    old = text_node.text or ''
                    base = _base_symbol(old, pair)
                    new = SYMBOLS[pair][base]
                    # Each change must preserve the identical underlying symbol.
                    if unicodedata.normalize('NFKC', old) != unicodedata.normalize('NFKC', new):
                        raise AssertionError(f'Underlying symbol changed: {old!r} -> {new!r}')
                    if _base_symbol(new, pair) != base:
                        raise AssertionError('Alphabet/base-symbol identity changed')
                    key = f'{pair[0]}/{pair[1]}/{base}'
                    encountered[key] += 1
                    if new != old:
                        text_node.text = new
                        changed[key] += 1
                        touched = True
                    props = run.find('m:rPr', NS)
                    scr = props.find('m:scr', NS)
                    sty = props.find('m:sty', NS)
                    if props.index(scr) > props.index(sty):
                        props.remove(scr)
                        props.insert(props.index(sty), scr)
                        reordered += 1
                        touched = True
                if before != _semantic_signature(root):
                    raise AssertionError(f'Mathematical semantic signature changed in {info.filename}')
                if count_before != len(root.xpath('//m:oMath', namespaces=NS)):
                    raise AssertionError('Native equation count changed')
                if touched:
                    data = etree.tostring(root, encoding='UTF-8', xml_declaration=True, standalone=True)
            records.append((info, data))
    # No package is written until every mathematical run has passed validation.
    if changed or reordered:
        fd, temporary = tempfile.mkstemp(prefix=path.stem + '_alphabet_', suffix='.docx', dir=path.parent)
        os.close(fd)
        try:
            with zipfile.ZipFile(temporary, 'w', compression=zipfile.ZIP_DEFLATED) as zout:
                for info, data in records:
                    zout.writestr(info, data)
            os.replace(temporary, path)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)
    return {
        'unicode_math_alphabet_runs_changed': sum(changed.values()),
        'unicode_math_alphabet_runs_checked': sum(encountered.values()),
        'math_run_property_orders_normalized': reordered,
        'native_math_objects_checked': checked_math_objects,
        'changes_by_alphabet_style_symbol': dict(sorted(changed.items())),
        'checked_by_alphabet_style_symbol': dict(sorted(encountered.items())),
        'semantic_signature_preserved': True,
        'per_symbol_nfkc_preserved': True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('target', type=Path)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    if args.source.resolve() == args.target.resolve():
        raise SystemExit('CLI requires separate SOURCE and TARGET paths')
    shutil.copy2(args.source, args.target)
    report = normalize_math_alphabets(args.target)
    payload = json.dumps(report, ensure_ascii=False, indent=2)
    if args.report:
        args.report.write_text(payload + '\n', encoding='utf-8')
    print(payload)


if __name__ == '__main__':
    main()
