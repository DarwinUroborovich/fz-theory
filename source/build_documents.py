#!/usr/bin/env python3
"""Build one language edition of the FZ article with native Word equations.

Requires Python 3.10+, python-docx, lxml, and Pandoc available on PATH.
The source Markdown files are read only. PDF generation and visual page review
are deliberately separate from this structural DOCX build.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import zipfile

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor, Twips
from lxml import etree
from math_alphabets import normalize_math_alphabets


ROOT = Path.cwd().resolve()
TMP = ROOT / 'tmp/publication_documents'
DEFAULT_OUT = ROOT / 'docs'
NS = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
    'm': 'http://schemas.openxmlformats.org/officeDocument/2006/math',
}
BODY_FONT = 'Times New Roman'
MATH_FONT = 'Cambria Math'
DELIMITER_PROPERTY_ORDER = ('begChr', 'sepChr', 'endChr', 'grow', 'shp', 'ctrlPr')


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def command(args, log_prefix):
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True,
                            encoding='utf-8', check=False)
    Path(str(log_prefix) + '.stdout.txt').write_text(result.stdout, encoding='utf-8')
    Path(str(log_prefix) + '.stderr.txt').write_text(result.stderr, encoding='utf-8')
    if result.returncode:
        raise RuntimeError(f'Command failed (exit {result.returncode}): {args[0]}\n{result.stderr}')
    if '[WARNING]' in result.stderr:
        raise RuntimeError(f'Pandoc warning requires correction:\n{result.stderr}')
    return result


def font_properties(rpr, name=BODY_FONT, size=None):
    fonts = rpr.find(qn('w:rFonts'))
    if fonts is None:
        fonts = OxmlElement('w:rFonts')
        rpr.insert(0, fonts)
    for attribute in list(fonts.attrib):
        if attribute.rsplit('}', 1)[-1].endswith('Theme'):
            del fonts.attrib[attribute]
    for attribute in ('ascii', 'hAnsi', 'eastAsia', 'cs'):
        fonts.set(qn('w:' + attribute), name)
    if size is not None:
        for tag in ('w:sz', 'w:szCs'):
            element = rpr.find(qn(tag))
            if element is None:
                element = OxmlElement(tag)
                rpr.append(element)
            element.set(qn('w:val'), str(round(size * 2)))


def get_style(doc, name, kind=WD_STYLE_TYPE.PARAGRAPH):
    if name not in doc.styles:
        return doc.styles.add_style(name, kind)
    return doc.styles[name]


def set_styles(doc):
    for style in doc.styles:
        if style.type in (WD_STYLE_TYPE.PARAGRAPH, WD_STYLE_TYPE.CHARACTER):
            style.font.name = BODY_FONT
            font_properties(style.element.get_or_add_rPr())
    normal = doc.styles['Normal']
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.line_spacing = 1.1
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.widow_control = True

    for name in ('Body Text', 'First Paragraph', 'Compact', 'Bibliography'):
        style = get_style(doc, name)
        style.base_style = normal
        style.font.size = Pt(12)
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.line_spacing = 1.1
        style.paragraph_format.space_before = Pt(0)
        style.paragraph_format.space_after = Pt(3 if name == 'Compact' else 6)
        style.paragraph_format.first_line_indent = Pt(0)
        style.paragraph_format.widow_control = True

    for name in ('Case Branch', 'Case Branch Final'):
        style = get_style(doc, name)
        style.base_style = normal
        style.font.size = Pt(12)
        style.paragraph_format.space_before = Pt(0)
        style.paragraph_format.space_after = Pt(0 if name == 'Case Branch' else 6)
        style.paragraph_format.line_spacing = 1.1
        style.paragraph_format.keep_together = True
        style.paragraph_format.keep_with_next = name == 'Case Branch'

    for level, size in ((1, 15), (2, 13), (3, 12), (4, 12)):
        style = get_style(doc, f'Heading {level}')
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.italic = level == 4
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.line_spacing = 1.1
        style.paragraph_format.space_before = Pt(12 if level == 1 else 10)
        style.paragraph_format.space_after = Pt(6 if level == 1 else 4)
        style.paragraph_format.keep_with_next = True
        style.paragraph_format.keep_together = True
        style.paragraph_format.widow_control = True
        style.paragraph_format.page_break_before = False
        for border in style.element.xpath('./w:pPr/w:pBdr'):
            border.getparent().remove(border)

    title = get_style(doc, 'Title')
    title.font.size = Pt(18)
    title.font.bold = True
    title.font.color.rgb = RGBColor(0, 0, 0)
    title.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.line_spacing = 1.1
    title.paragraph_format.space_before = Pt(0)
    title.paragraph_format.space_after = Pt(12)
    title.paragraph_format.keep_with_next = True
    for border in title.element.xpath('./w:pPr/w:pBdr'):
        border.getparent().remove(border)
    for name, size in (('Subtitle', 13), ('Author', 12), ('Date', 11)):
        style = get_style(doc, name)
        style.base_style = normal
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        style.paragraph_format.space_after = Pt(6)
        style.paragraph_format.keep_with_next = True

    for name in ('Footnote Text', 'Endnote Text'):
        style = get_style(doc, name)
        style.base_style = normal
        style.font.size = Pt(10)
        style.paragraph_format.line_spacing = 1.0
        style.paragraph_format.space_before = Pt(0)
        style.paragraph_format.space_after = Pt(3)
        style.paragraph_format.first_line_indent = Pt(0)
        style.paragraph_format.widow_control = True
    for name in ('Footnote Reference', 'Endnote Reference'):
        style = get_style(doc, name, WD_STYLE_TYPE.CHARACTER)
        style.font.superscript = True
    for name in ('Header', 'Footer', 'Caption', 'Table Caption'):
        style = get_style(doc, name)
        style.font.size = Pt(10)
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.space_before = Pt(0)
        style.paragraph_format.space_after = Pt(0)
    link = get_style(doc, 'Hyperlink', WD_STYLE_TYPE.CHARACTER)
    link.font.color.rgb = RGBColor(0, 0, 0)
    link.font.underline = True

    defaults = doc.styles.element.find(qn('w:docDefaults'))
    if defaults is not None:
        rdefault = defaults.find(qn('w:rPrDefault'))
        if rdefault is not None:
            rpr = rdefault.find(qn('w:rPr'))
            if rpr is not None:
                font_properties(rpr, size=12)


def set_page_layout(doc):
    for section in doc.sections:
        section.page_width = Inches(8.5)
        section.page_height = Inches(11)
        section.top_margin = section.bottom_margin = Inches(1)
        section.left_margin = section.right_margin = Inches(1)
        section.header_distance = section.footer_distance = Inches(0.5)
        section.different_first_page_header_footer = False


def page_field(paragraph):
    paragraph.clear()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.style = 'Footer'
    for typ, text in (('begin', None), ('instruction', ' PAGE '),
                      ('separate', None), ('text', '1'), ('end', None)):
        run = paragraph.add_run()
        run.font.name = BODY_FONT
        run.font.size = Pt(10)
        if typ == 'instruction':
            element = OxmlElement('w:instrText')
            element.set(qn('xml:space'), 'preserve')
            element.text = text
        elif typ == 'text':
            element = OxmlElement('w:t')
            element.text = text
        else:
            element = OxmlElement('w:fldChar')
            element.set(qn('w:fldCharType'), typ)
        run._r.append(element)


def add_page_numbers(doc):
    for section in doc.sections:
        section.footer.is_linked_to_previous = False
        footer = section.footer
        for p in list(footer.paragraphs)[1:]:
            p._p.getparent().remove(p._p)
        page_field(footer.paragraphs[0])
    settings = doc.settings.element
    update = settings.find(qn('w:updateFields'))
    if update is None:
        update = OxmlElement('w:updateFields')
        settings.append(update)
    update.set(qn('w:val'), 'true')
    # Native Office math uses its mathematical font for extensible symbols.
    math_pr = settings.find(qn('m:mathPr'))
    if math_pr is None:
        math_pr = OxmlElement('m:mathPr')
        settings.append(math_pr)
    math_font = math_pr.find(qn('m:mathFont'))
    if math_font is None:
        math_font = OxmlElement('m:mathFont')
        math_pr.insert(0, math_font)
    math_font.set(qn('m:val'), MATH_FONT)


def create_reference(path):
    doc = Document()
    set_styles(doc)
    set_page_layout(doc)
    add_page_numbers(doc)
    doc.save(path)


def visible_text(element):
    return ''.join(element.xpath('.//w:t/text() | .//m:t/text()'))


def style_tables(doc):
    for table in doc.tables:
        table.autofit = False
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        columns = len(table.columns)
        lengths = []
        numeric = []
        for col in range(columns):
            texts = [visible_text(row.cells[col]._tc).strip() for row in table.rows]
            lengths.append(max((min(120, len(t)) for t in texts), default=12))
            body = [t for t in texts[1:] if t]
            numeric.append(bool(body) and all(re.fullmatch(r'[\d\s.,/()=+−\-×·%]+', t) for t in body))
        weights = [max(3.0, math.sqrt(max(1, n))) for n in lengths]
        widths = [round(9360 * weight / sum(weights)) for weight in weights]
        widths[-1] += 9360 - sum(widths)
        for col, width in zip(table.columns, widths):
            col.width = Twips(width)
        tblpr = table._tbl.tblPr
        tblw = tblpr.find(qn('w:tblW'))
        if tblw is None:
            tblw = OxmlElement('w:tblW')
            tblpr.append(tblw)
        tblw.set(qn('w:type'), 'dxa')
        tblw.set(qn('w:w'), '9360')
        borders = tblpr.find(qn('w:tblBorders'))
        if borders is None:
            borders = OxmlElement('w:tblBorders')
            tblpr.append(borders)
        for side in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            element = borders.find(qn('w:' + side))
            if element is None:
                element = OxmlElement('w:' + side)
                borders.append(element)
            for key, value in (('val', 'single'), ('sz', '4'), ('color', 'D9D9D9')):
                element.set(qn('w:' + key), value)
        for ri, row in enumerate(table.rows):
            trpr = row._tr.get_or_add_trPr()
            if trpr.find(qn('w:cantSplit')) is None:
                trpr.append(OxmlElement('w:cantSplit'))
            if ri == 0 and trpr.find(qn('w:tblHeader')) is None:
                trpr.append(OxmlElement('w:tblHeader'))
            for ci, cell in enumerate(row.cells):
                cell.width = Twips(widths[min(ci, columns-1)])
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
                tcpr = cell._tc.get_or_add_tcPr()
                margins = tcpr.find(qn('w:tcMar'))
                if margins is None:
                    margins = OxmlElement('w:tcMar')
                    tcpr.append(margins)
                for side in ('top', 'left', 'bottom', 'right'):
                    item = margins.find(qn('w:' + side))
                    if item is None:
                        item = OxmlElement('w:' + side)
                        margins.append(item)
                    item.set(qn('w:type'), 'dxa')
                    item.set(qn('w:w'), '80')
                if ri == 0:
                    shading = tcpr.find(qn('w:shd'))
                    if shading is None:
                        shading = OxmlElement('w:shd')
                        tcpr.append(shading)
                    shading.set(qn('w:fill'), 'EDEDED')
                    shading.set(qn('w:val'), 'clear')
                for p in cell.paragraphs:
                    p.paragraph_format.space_after = Pt(3)
                    p.paragraph_format.line_spacing = 1.1
                    p.paragraph_format.keep_with_next = ri == 0
                    p.alignment = (WD_ALIGN_PARAGRAPH.RIGHT if numeric[min(ci, columns-1)]
                                   else WD_ALIGN_PARAGRAPH.LEFT)
                    for run in p.runs:
                        font_properties(run._r.get_or_add_rPr(), size=12)
                        if ri == 0:
                            run.bold = True


def normalize_notes(path):
    with zipfile.ZipFile(path) as archive:
        contents = {item.filename: archive.read(item.filename) for item in archive.infolist()}
    for name in ('word/footnotes.xml', 'word/endnotes.xml'):
        if name not in contents:
            continue
        root = etree.fromstring(contents[name])
        for run in root.xpath('.//w:r', namespaces=NS):
            rpr = run.find(qn('w:rPr'))
            if rpr is None:
                rpr = OxmlElement('w:rPr')
                run.insert(0, rpr)
            font_properties(rpr, size=10)
        contents[name] = etree.tostring(root, encoding='UTF-8', xml_declaration=True, standalone=True)
    with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in contents.items():
            archive.writestr(name, data)


def content_signature(path):
    result = {}
    with zipfile.ZipFile(path) as archive:
        for name in ('word/document.xml', 'word/footnotes.xml', 'word/endnotes.xml'):
            if name in archive.namelist():
                root = etree.fromstring(archive.read(name))
                result[name] = root.xpath('.//w:t/text() | .//m:t/text()', namespaces=NS)
    return result


def fill_native_empty_matrix_cells(path):
    """Keep empty alignment cells valid in both Word and LibreOffice.

    Pandoc emits an empty m:e for a continuation row's left alignment cell.
    A preserved space has the same layout meaning and avoids a parser error
    in LibreOffice's conversion of that cell to its native formula language.
    """
    with zipfile.ZipFile(path) as archive:
        contents = {name: archive.read(name) for name in archive.namelist()}
    count = 0
    for name in ('word/document.xml', 'word/footnotes.xml', 'word/endnotes.xml'):
        if name not in contents:
            continue
        root = etree.fromstring(contents[name])
        for cell in root.xpath('.//m:mr/m:e[not(*)]', namespaces=NS):
            run = etree.SubElement(cell, qn('m:r'))
            text = etree.SubElement(run, qn('m:t'))
            text.set(qn('xml:space'), 'preserve')
            text.text = ' '
            count += 1
        contents[name] = etree.tostring(root, encoding='UTF-8', xml_declaration=True, standalone=True)
    with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in contents.items():
            archive.writestr(name, data)
    return count


def normalize_native_math_compatibility(path):
    r"""Preserve native equation semantics across Word and LibreOffice.

    Delimiter properties must use the OOXML sequence begChr, sepChr, endChr,
    grow, shp, ctrlPr. A different sequence can make LibreOffice discard the
    closing delimiter, including vertical bars, square brackets and rounding
    brackets. Only property order changes; delimiter values are preserved.

    Pandoc's standalone upright backslash for \setminus is expressed with the
    equivalent Unicode set-difference operator U+2216. The literal backslash
    can otherwise be misread as StarMath syntax during LibreOffice import.
    """
    before = content_signature(path)
    with zipfile.ZipFile(path) as archive:
        contents = {name: archive.read(name) for name in archive.namelist()}
    order = {name: i for i, name in enumerate(DELIMITER_PROPERTY_ORDER)}
    reordered = set_differences = 0
    for name in ('word/document.xml', 'word/footnotes.xml', 'word/endnotes.xml'):
        if name not in contents:
            continue
        root = etree.fromstring(contents[name])
        for properties in root.xpath('.//m:dPr', namespaces=NS):
            children = list(properties)
            if any(etree.QName(child).localname not in order for child in children):
                raise ValueError(f'Unsupported native delimiter property in {name}')
            normalized = sorted(children, key=lambda child: order[etree.QName(child).localname])
            if children != normalized:
                properties[:] = normalized
                reordered += 1
        for token in root.xpath('.//m:r/m:t', namespaces=NS):
            if token.text == '\\' and token.getparent().xpath(
                    './m:rPr/m:sty[@m:val="p"]', namespaces=NS):
                token.text = '\u2216'
                set_differences += 1
        contents[name] = etree.tostring(root, encoding='UTF-8', xml_declaration=True, standalone=True)
    with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in contents.items():
            archive.writestr(name, data)
    after = content_signature(path)
    assert before.keys() == after.keys(), 'Math normalization changed document parts'
    changed_tokens = 0
    for name, original in before.items():
        assert len(original) == len(after[name]), 'Math normalization changed token count'
        for old, new in zip(original, after[name]):
            if old != new:
                assert (old, new) == ('\\', '\u2216'), 'Unexpected native math text change'
                changed_tokens += 1
    assert changed_tokens == set_differences
    return {'native_delimiter_property_reorders': reordered,
            'native_set_difference_normalizations': set_differences}


def bind_inline_math_punctuation(path):
    """Keep following punctuation with inline equations without invisible text.

    LibreOffice may otherwise start a line with a comma or full stop following
    an inline OMML object. Move only immediately adjacent ordinary punctuation
    into a plain native math run at the end of that same object. The complete
    text sequence and number of equations must remain exactly unchanged.
    """
    before = content_signature(path)
    with zipfile.ZipFile(path) as archive:
        contents = {name: archive.read(name) for name in archive.namelist()}
    bindings = 0
    for name in ('word/document.xml', 'word/footnotes.xml', 'word/endnotes.xml'):
        if name not in contents:
            continue
        root = etree.fromstring(contents[name])
        equation_count = len(root.xpath('.//m:oMath', namespaces=NS))
        # A direct child of w:p is inline; display equations have m:oMathPara.
        for equation in root.xpath('.//w:p/m:oMath', namespaces=NS):
            following = equation.getnext()
            if following is None or following.tag != qn('w:r'):
                continue
            texts = following.findall(qn('w:t'))
            if not texts:
                continue
            text = texts[0]
            value = text.text or ''
            match = re.match(r'^[,.;:!?]+', value)
            if not match:
                continue
            punctuation = match.group()
            run = etree.SubElement(equation, qn('m:r'))
            properties = etree.SubElement(run, qn('m:rPr'))
            style = etree.SubElement(properties, qn('m:sty'))
            style.set(qn('m:val'), 'p')
            etree.SubElement(run, qn('m:t')).text = punctuation
            text.text = value[len(punctuation):]
            bindings += 1
        assert len(root.xpath('.//m:oMath', namespaces=NS)) == equation_count
        contents[name] = etree.tostring(root, encoding='UTF-8', xml_declaration=True, standalone=True)
    with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in contents.items():
            archive.writestr(name, data)
    after = content_signature(path)
    assert before.keys() == after.keys(), 'Punctuation binding changed document parts'
    for name, tokens in before.items():
        assert ''.join(tokens) == ''.join(after[name]), 'Punctuation binding changed document text'
    return bindings


def finish_docx(raw_path, output_path, language='en'):
    before = content_signature(raw_path)
    doc = Document(raw_path)
    set_styles(doc)
    set_page_layout(doc)
    language_tag = {'ru': 'ru-RU', 'en': 'en-US'}[language]
    for rpr in doc.styles.element.xpath('.//w:rPr'):
        lang = rpr.find(qn('w:lang'))
        if lang is None:
            lang = OxmlElement('w:lang')
            rpr.append(lang)
        lang.set(qn('w:val'), language_tag)
    paragraphs = doc.paragraphs
    for index, paragraph in enumerate(paragraphs):
        paragraph.paragraph_format.widow_control = True
        if paragraph.style.name.startswith('Heading'):
            paragraph.paragraph_format.keep_with_next = True
            paragraph.paragraph_format.keep_together = True
            if paragraph.text.startswith(('Приложение ', 'Appendix ')):
                paragraph.paragraph_format.page_break_before = True
        if paragraph._p.xpath('./m:oMathPara'):
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            paragraph.paragraph_format.keep_together = True
        elif index + 1 < len(paragraphs) and paragraphs[index + 1]._p.xpath('./m:oMathPara'):
            # Keep short lead-ins and colon introductions with their equations.
            introduction = ''.join(paragraph._p.xpath('.//w:t/text() | .//m:t/text()')).strip()
            if introduction.endswith(':') or len(introduction) <= 80:
                paragraph.paragraph_format.keep_with_next = True
        for run in paragraph.runs:
            font_properties(run._r.get_or_add_rPr())
    style_tables(doc)
    add_page_numbers(doc)
    doc.core_properties.last_modified_by = doc.core_properties.author
    doc.core_properties.comments = ''
    doc.core_properties.version = '2.4'
    doc.save(output_path)
    normalize_notes(output_path)
    if before != content_signature(output_path):
        raise AssertionError('Formatting changed the document text or mathematical text.')


def walk(node):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from walk(value)


def expand_piecewise_math(ast, language='en'):
    """Render simple piecewise definitions as separate conditional equalities.

    This changes only the Word presentation, not the Markdown source.
    The common prefix and any common suffix apply to every branch. Parentheses
    protect each branch when a suffix operator follows the cases construct.
    Unsupported structures fail explicitly rather than guessing a rewrite.
    """
    changes = []

    def expand(block):
        if not isinstance(block, dict) or block.get('t') not in ('Para', 'Plain'):
            return None
        inlines = block.get('c', [])
        if len(inlines) != 1 or inlines[0].get('t') != 'Math':
            return None
        kind, latex = inlines[0]['c']
        if kind.get('t') != 'DisplayMath' or r'\begin{cases}' not in latex:
            return None
        if latex.count(r'\begin{cases}') != 1 or latex.count(r'\end{cases}') != 1:
            raise ValueError('Nested piecewise expressions require explicit presentation.')
        prefix, rest = latex.split(r'\begin{cases}', 1)
        body, suffix = rest.split(r'\end{cases}', 1)
        prefix, suffix = prefix.strip(), suffix.strip()
        if not prefix.endswith('='):
            raise ValueError('Only standalone piecewise equality definitions are normalized.')
        suffix = suffix.rstrip('.,;').strip()
        if suffix and not re.fullmatch(r'\\\s*\\oplus\s+D_t\^\{\\rm\s+post\}', suffix):
            raise ValueError('Unrecognized common suffix after cases; check its algebraic scope: ' + suffix)
        rows = [row.strip() for row in re.split(r'\\\\(?:\[[^\]]*\])?\s*', body) if row.strip()]
        equations = []
        for index, row in enumerate(rows):
            if row.count('&') != 1:
                raise ValueError('Every piecewise row must have exactly one condition separator.')
            value, condition = (part.strip().rstrip('.,;').strip() for part in row.split('&', 1))
            if not value or not condition:
                raise ValueError('Empty piecewise value or condition.')
            expression = value if not suffix else r'\left(' + value + r'\right)' + suffix
            condition_word = {'ru': 'при ', 'en': 'if '}[language]
            equation = prefix + expression + r',\qquad\text{' + condition_word + '}' + condition
            equation += '.' if index == len(rows) - 1 else ','
            equations.append(equation)
        changes.append({'source': latex, 'conditional_equalities': equations})
        return [
            {'t': 'Div', 'c': [
                ['', [], [['custom-style', 'Case Branch Final' if i == len(equations)-1 else 'Case Branch']]],
                [{'t': 'Para', 'c': [{'t': 'Math', 'c': [{'t': 'DisplayMath'}, equation]}]}]
            ]}
            for i, equation in enumerate(equations)
        ]

    def transform(node):
        if isinstance(node, dict):
            return {key: transform(value) for key, value in node.items()}
        if isinstance(node, list):
            output = []
            for item in node:
                expanded = expand(item)
                output.extend(transform(expanded)) if expanded is not None else output.append(transform(item))
            return output
        return node

    output = transform(ast)
    for node in walk(output):
        if node.get('t') == 'Math':
            latex = node['c'][1]
            if r'\begin{cases}' in latex:
                raise ValueError('A piecewise expression is not an isolated display block.')
            if r'\underbrace' in latex:
                raise ValueError('Underbrace rendering has not been validated; use an explicit annotation.')
    return output, changes


def validate_markdown(text):
    definitions = re.findall(r'^\[\^([^\]]+)\]:', text, flags=re.M)
    references = re.findall(r'\[\^([^\]]+)\](?!:)', text)
    duplicates = [name for name, number in Counter(definitions).items() if number != 1]
    missing = sorted(set(references) - set(definitions))
    unused = sorted(set(definitions) - set(references))
    if duplicates or missing or unused:
        raise ValueError(f'Footnote definitions require correction: duplicate={duplicates}, missing={missing}, unused={unused}')
    if not definitions:
        raise ValueError('The publication requires native source footnotes.')
    if '\ufffd' in text:
        raise ValueError('Unicode replacement character found in source.')
    return {'footnote_definitions': len(definitions), 'footnote_references': len(references)}


def validate_converted_markup(part, part_name):
    r"""Check prose and native math without joining a set difference to its operand.

    Pandoc represents \\setminus as an isolated, upright backslash OMML token.
    Concatenating that token with the next variable would invent a TeX command
    (for example ``\\A``) that does not occur in the document. Only this native
    operator token is normalized for validation; the DOCX itself is unchanged.
    Actual backslash commands, including commands split over text runs, remain
    subject to the same check in both prose and mathematical content.
    """
    unconverted = re.compile(r'\\[A-Za-z]+|\$\$|\[\^[^\]]+\]')
    for paragraph in part.xpath('.//w:p', namespaces=NS):
        prose = ''.join(paragraph.xpath('.//w:t/text()', namespaces=NS))
        if unconverted.search(prose):
            raise ValueError(f'Unconverted text or footnote markup in {part_name}: {prose[:200]}')
        for equation in paragraph.xpath('.//m:oMath', namespaces=NS):
            chunks = []
            for token in equation.xpath('.//m:t', namespaces=NS):
                value = token.text or ''
                if value == '\\' and token.getparent().xpath(
                        './m:rPr/m:sty[@m:val="p"]', namespaces=NS):
                    value = '\u2216'
                chunks.append(value)
            mathematical = ''.join(chunks)
            if unconverted.search(mathematical):
                raise ValueError(f'Unconverted mathematical markup in {part_name}: {mathematical[:200]}')


def validate_docx(path, expected_math):
    with zipfile.ZipFile(path) as archive:
        body = etree.fromstring(archive.read('word/document.xml'))
        notes = etree.fromstring(archive.read('word/footnotes.xml'))
        references = body.xpath('.//w:footnoteReference/@w:id', namespaces=NS)
        ordinary_notes = [n for n in notes if n.get(qn('w:type'), 'normal')
                          not in ('separator', 'continuationSeparator', 'continuationNotice')]
        identifiers = [n.get(qn('w:id')) for n in ordinary_notes]
        assert len(identifiers) == len(set(identifiers)), 'Duplicate footnote definitions'
        assert len(references) == len(set(references)), 'Duplicate native footnote reference IDs'
        assert references and set(references) == set(identifiers), 'Unresolved or unused footnote IDs'
        for note in ordinary_notes:
            assert ''.join(note.xpath('.//w:t/text()', namespaces=NS)).strip(), 'Empty footnote'
        count = 0
        for name in ('word/document.xml', 'word/footnotes.xml', 'word/endnotes.xml'):
            if name not in archive.namelist():
                continue
            part = etree.fromstring(archive.read(name))
            count += len(part.xpath('.//m:oMath', namespaces=NS))
            validate_converted_markup(part, name)
            for properties in part.xpath('.//m:dPr', namespaces=NS):
                positions = [DELIMITER_PROPERTY_ORDER.index(etree.QName(child).localname)
                             for child in properties]
                assert positions == sorted(positions), 'Unnormalized native delimiter properties'
            assert not part.xpath('.//m:r/m:t[text()="\\"]', namespaces=NS), 'Literal backslash remains in native math'
        assert count == expected_math, (count, expected_math)
        assert count > 0, 'No native Office Math equations found'
        tables = body.xpath('.//w:tbl', namespaces=NS)
        assert all(t.xpath('./w:tr[1]/w:trPr/w:tblHeader', namespaces=NS) for t in tables)
        footer_parts = [n for n in archive.namelist() if re.fullmatch(r'word/footer\d+\.xml', n)]
        assert footer_parts, 'No footer part'
        assert any('PAGE' in archive.read(n).decode('utf-8') for n in footer_parts), 'No PAGE field'
        return {'native_math_count': count, 'native_footnotes': len(identifiers),
                'tables': len(tables), 'raw_tex_fragments': 0, 'native_page_field': True}


def build(source, destination, temporary, language='en'):
    temporary.mkdir(parents=True, exist_ok=True)
    destination.mkdir(parents=True, exist_ok=True)
    markdown_info = validate_markdown(source)
    article = destination / f'ARTICLE_{language.upper()}.md'
    article.write_text(source, encoding='utf-8')
    pandoc = shutil.which('pandoc')
    if not pandoc:
        raise RuntimeError('Pandoc is required for native Word equations and footnotes.')
    ast_path = temporary / 'article_ast.json'
    command([pandoc, str(article), '--from=markdown+tex_math_dollars+footnotes',
             '--to=json', '--standalone', '--fail-if-warnings', '--output', str(ast_path)],
            temporary / 'pandoc_reader')
    ast = json.loads(ast_path.read_text(encoding='utf-8'))
    source_math_count = sum(n.get('t') == 'Math' for n in walk(ast))
    ast, piecewise_changes = expand_piecewise_math(ast, language)
    math_nodes = [n for n in walk(ast) if n.get('t') == 'Math']
    roman_declarations = 0
    for node in math_nodes:
        # Pandoc's native-math parser accepts mathrm reliably, but not every
        # legacy {\rm ...} declaration. Both forms denote the same upright text.
        node['c'][1], count = re.subn(r'\{\\rm\s+([^{}]+)\}',
                                     lambda match: r'{\mathrm{' + match.group(1) + '}}',
                                     node['c'][1])
        roman_declarations += count
    headers = [n for n in walk(ast) if n.get('t') == 'Header']
    if headers:
        # The YAML title is separate from the numbered article sections.
        offset = min(n['c'][0] for n in headers) - 1
        for header in headers:
            header['c'][0] -= offset
    for node in walk(ast):
        if node.get('t') == 'Image' and re.match(r'https?://', node['c'][2][0]):
            raise ValueError('Remote image downloads are not permitted in this build.')
    normalized_ast = temporary / 'article_docx_ast.json'
    normalized_ast.write_text(json.dumps(ast, ensure_ascii=False), encoding='utf-8')
    reference = temporary / 'reference.docx'
    create_reference(reference)
    raw_docx = temporary / 'article_raw.docx'
    command([pandoc, str(normalized_ast), '--from=json', '--to=docx', '--standalone',
             '--reference-doc', str(reference), '--fail-if-warnings', '--output', str(raw_docx)],
            temporary / 'pandoc_docx')
    filled_cells = fill_native_empty_matrix_cells(raw_docx)
    native_compatibility = normalize_native_math_compatibility(raw_docx)
    native_alphabets = normalize_math_alphabets(raw_docx)
    punctuation_bindings = bind_inline_math_punctuation(raw_docx)
    final_docx = destination / f'FZ_Theory_2_4_{language.upper()}.docx'
    finish_docx(raw_docx, final_docx, language)
    structural = validate_docx(final_docx, len(math_nodes))
    report = {
        'status': 'STRUCTURAL_CHECKS_PASS', 'visual_review_pending': True,
        'language': language, 'source': markdown_info, 'docx': structural,
        'source_math_count': source_math_count,
        'native_piecewise_expansions': piecewise_changes,
        'preserved_space_alignment_cells': filled_cells,
        **native_compatibility,
        'native_mathematical_alphabets': native_alphabets,
        'native_inline_punctuation_bindings': punctuation_bindings,
        'upright_math_declaration_normalizations': roman_declarations,
        'body_font': BODY_FONT, 'native_math_font': MATH_FONT,
        'page': 'US Letter, 1 inch margins',
        'files': {p.name: {'bytes': p.stat().st_size, 'sha256': sha256(p)}
                  for p in (article, final_docx)},
        'note': 'Generate the PDF with the document renderer and inspect every page before delivery.',
    }
    (temporary / 'build_report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return final_docx


SMOKE_TEST = r'''---
title: "Проверка формул и оформления"
author: "DarwinUroborovich"
date: "9 декабря 2026 года"
lang: ru-RU
---

## Формулы и ссылка

Нативные формулы Word: $\mathbb P(A)=1-(1-p)^N$ и $M_{n+1}=U(M_n,E_n)$.
Ссылка на источник оформляется настоящей сноской.[^test]

$$
n\bmod 3,\qquad
Q=\begin{pmatrix}1-\varepsilon&0&\varepsilon\\
\varepsilon&0&1-\varepsilon\\0&0&1\end{pmatrix}.
$$

$$
F(E,M,W,1)=\begin{cases}
(1-E,E,1,1),&M\ne E,\\
(1-E,E,0,1),&M=E,\ W=1,\\
(1-E,E,0,0),&M=E,\ W=0.
\end{cases}
$$

$$
M_{t+1}=\begin{cases}O_t,&O_t\in\{0,1\},\\
\widehat M_t,&O_t=\bot\end{cases}\ \oplus D_t^{\rm post}.
$$

$$
\begin{aligned}
P_h={}&\mathbb P(S_0\in A,\eta_1=\cdots=\eta_h=0)\\
&+\mathbb P(S_0\in B,\eta_1=1,\eta_2=\cdots=\eta_h=0).
\end{aligned}
$$

| Условие | Значение |
| --- | ---: |
| Число законов | $8^8$ |
| Выделенное семейство | $4^6$ |

[^test]: Rick Durrett, *Probability: Theory and Examples*, 5th ed. Cambridge University Press, 2019. https://sites.math.duke.edu/~rtd/PTE/PTE5_011119.pdf.
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--language', choices=('en', 'ru'), default='en',
                        help='Edition to build (default: en).')
    parser.add_argument('--main', type=Path)
    parser.add_argument('--supplement', type=Path)
    parser.add_argument('--output-dir', type=Path, default=DEFAULT_OUT)
    parser.add_argument('--smoke-test', action='store_true',
                        help='Build only the isolated test document under tmp/.')
    args = parser.parse_args()
    TMP.mkdir(parents=True, exist_ok=True)
    if args.smoke_test:
        build(SMOKE_TEST, TMP / 'smoke/output', TMP / 'smoke/build', args.language)
        return
    code = args.language.upper()
    if args.main is None:
        args.main = ROOT / f'source/FZ_Article_Main_{code}.md'
    if args.supplement is None:
        args.supplement = ROOT / f'source/FZ_Mathematical_Supplement_{code}.md'
    args.main, args.supplement = args.main.resolve(), args.supplement.resolve()
    args.output_dir = args.output_dir.resolve()
    initial = {p: p.read_bytes() for p in (args.main, args.supplement)}
    source = initial[args.main].decode('utf-8').rstrip() + '\n\n' + initial[args.supplement].decode('utf-8').lstrip()
    if not source.endswith('\n'):
        source += '\n'
    build(source, args.output_dir, TMP / ('final_' + args.language), args.language)
    for path, data in initial.items():
        assert path.read_bytes() == data, f'Source changed during build: {path.name}'


if __name__ == '__main__':
    main()
