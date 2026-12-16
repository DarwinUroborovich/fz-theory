# FZ Theory: Primary Life, Internal Time, and Nested Realities

**DarwinUroborovich**  
Conceptual preprint, version **2.4**  
Manuscript dated 9 December 2026 · Released 16 December 2026

[Version 2.4 DOI](https://doi.org/10.5281/zenodo.25289590) · [English PDF](docs/FZ_Theory_2_4_EN.pdf) · [PDF на русском](docs/FZ_Theory_2_4_RU.pdf) · [Русское описание](README_RU.md)

**English is the primary edition for reading and citation.** The [English article](ARTICLE_EN.md) and the [complete Russian edition](ARTICLE_RU.md) each contain all nine sections, mathematical Appendices A–E and references. They share the same results and verification code.

## About the Work

FZ examines the origin of primary life and its foundation. Its subject is not limited to terrestrial biology or the history of the observable Universe: primacy is defined by position in a chain of realizations, and possible nested realities are treated as systems supported by other carriers.

The central hypothesis describes the joint realization of a generative foundation and a self-sustaining observing organization: a minimal self-consistent pair, MSCP. Internal time is specified through relations between changes and clock readings; memory enables the recording of a history.

The article distinguishes ontological postulates, conditional mathematical results, and requirements for physical application. Its formal treatment covers:

- First-success criteria based on conditional probabilities and the limits of the infinity argument.
- Distinctions between measures on laws, initial states, and observed histories.
- The causal contribution of memory and its advantage over a specified reactive class.
- Recovery after errors and preservation of organization under noise.
- Internal clocks, reparameterization of the full dynamics, and realizations with carrier delays.

The finite constructions and numerical examples have explicitly stated scopes. They do not specify a physical probability for the origin of primary life. The connection between formal success and realization is formulated as a separate hypothesis and research direction.

## Read the Article

| Material | English edition | Russian edition |
| --- | --- | --- |
| Complete article and mathematical appendices in Markdown | [ARTICLE_EN.md](ARTICLE_EN.md) | [ARTICLE_RU.md](ARTICLE_RU.md) |
| Complete article and appendices in PDF | [FZ_Theory_2_4_EN.pdf](docs/FZ_Theory_2_4_EN.pdf) | [FZ_Theory_2_4_RU.pdf](docs/FZ_Theory_2_4_RU.pdf) |
| Editable Word document | [FZ_Theory_2_4_EN.docx](docs/FZ_Theory_2_4_EN.docx) | [FZ_Theory_2_4_RU.docx](docs/FZ_Theory_2_4_RU.docx) |
| Main article source | [FZ_Article_Main_EN.md](source/FZ_Article_Main_EN.md) | [FZ_Article_Main_RU.md](source/FZ_Article_Main_RU.md) |
| Mathematical supplement source | [FZ_Mathematical_Supplement_EN.md](source/FZ_Mathematical_Supplement_EN.md) | [FZ_Mathematical_Supplement_RU.md](source/FZ_Mathematical_Supplement_RU.md) |

Document builder: [build_documents.py](source/build_documents.py). Instructions for rebuilding both editions: [BUILD.md](source/BUILD.md).

## What changed since v1.0.7

For independent trials with the same success probability $p$, the exact probability of at least one success in $N$ trials is $1-(1-p)^N$. The exponential expression $1-e^{-Np}$ approximates it in the rare-event regime. With two attempts and $p=1/2$, the two values are $0.75$ and approximately $0.6321$. Sections 3.2–3.7 give the assumptions, error bounds and extensions to dependent trials.

The previous manuscript, examples and test suite remain available in the [v1.0.7 snapshot](https://github.com/DarwinUroborovich/fz-theory/tree/v1.0.7). The checks below apply to the current editions.

## Reproducibility

The [reproducibility directory](reproducibility/README_EN.md) contains seven executable modules, a common runner, and recorded results. These include exhaustive enumeration of three-bit laws, memory and recovery checks, and calculations of probabilities and minimum integer thresholds with precision control.

From the repository root on Linux, verify the checksums before running the calculations. Each run writes a fresh execution manifest, so its checksum changes even when the numerical results match.

```bash
sha256sum --check SHA256SUMS
cd reproducibility
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B run_checks.py
```

The recorded execution environment uses Python 3.12 and NumPy 2.3.5. The exact interpreter version, module statuses, actual stdout/stderr, and source SHA-256 checksums are recorded in the [execution manifest](reproducibility/results/run_manifest.json). The directory guide explains the reduced run without exhaustive enumeration and the environment requirements.

General claims about arbitrary horizons and infinite sequences rely on the proofs in the article. The programs verify finite formulations and the specified numerical cases. Both language editions use the same programs and recorded results.

## Citation

DarwinUroborovich. (2026). *FZ Theory: Primary Life, Internal Time, and Nested Realities* (version 2.4). Conceptual preprint. [https://doi.org/10.5281/zenodo.25289590](https://doi.org/10.5281/zenodo.25289590)

The [citation file](CITATION.cff) records both article languages. The [Zenodo concept DOI](https://doi.org/10.5281/zenodo.17613143) covers the entire series. For the historical v1.0.7 release, use its [archived record](https://doi.org/10.5281/zenodo.17618349).

## License

The materials are distributed under the [MIT License](LICENSE), retained from the original project. The author's pseudonym is DarwinUroborovich. The historical copyright notice is preserved in the license file.

Version changes are recorded in [CHANGELOG.md](CHANGELOG.md). Release notes are available in [English](RELEASE_NOTES_EN.md) and [Russian](RELEASE_NOTES_RU.md).
