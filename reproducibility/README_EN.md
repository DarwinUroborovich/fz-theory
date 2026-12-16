# Reproducible FZ Calculations

This directory contains executable checks of the finite constructions and numerical results in the article. It is self-contained: the scripts do not access the network, APIs, or files outside this directory. Probabilities in finite examples are computed exactly using `fractions.Fraction`; numerical probabilities and integer thresholds are computed with precision control using `decimal.Decimal`.

The programs and recorded results are shared by the complete Russian and English editions of version 2.4. The [Russian guide](README_RU.md) describes the same checks.

## Running the Checks

The reproducible environment is Python 3.12 and NumPy 2.3.5. The exact interpreter version and actual execution time are recorded in [results/run_manifest.json](results/run_manifest.json).

From this directory:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B run_checks.py
```

If a suitable environment is already installed:

```bash
python3 -B run_checks.py
```

The `-O` option must not be used: it disables the `assert` statements that check the equalities. The common runner explicitly rejects this mode.

To run from another working directory, provide the absolute path to `run_checks.py`. All results are saved beside the scripts in the `results` subdirectory.

## Checks Included

| Module | What it checks |
| --- | --- |
| [finite_family_counts.py](finite_family_counts.py) | Exhaustive enumeration of 16,777,216 three-bit laws; the distinguished family; 590 distinct sequences; saturations under relabeling; closure of the viable sector when recovery is possible from both phases. |
| [memory_controller_checks.py](memory_controller_checks.py) | Operation of a one-bit memory controller in a 24-state environment; the reactive class; the recovery domain; dependence on error timing; formulas for repeated interventions. |
| [memory_prior_noise_checks.py](memory_prior_noise_checks.py) | A nonuniform prior for the hidden bit; correlated noncritical errors; the distinction between pairwise and joint independence. |
| [controller_noise_checks.py](controller_noise_checks.py) | Finite horizons across the tested range; the exact optimum for two trials; the need for fresh critical noise; errors before action and after writing; conditional risks. |
| [intervention_checks.py](intervention_checks.py) | Nonidentifiability of an intervention's effect from a single history; measures on pairs and histories; dependent noise; different initial measures; numerical comparison across Decimal precision levels. |
| [recovery_information_checks.py](recovery_information_checks.py) | The three-bit recovery limitation; a four-bit reserve; the survival recurrence; biased and correlated overwrites; mutual information. |
| [probability_numerics.py](probability_numerics.py) | Bernoulli success probability; outer error bounds; the minimum integer threshold for 99 percent at p = 10^-10, 10^-100, and 10^-500; exact equality cases and input validation. |

Exhaustive enumeration requires NumPy and allocates arrays containing all three-bit tables. For an environment without NumPy or with limited memory, an explicitly reduced run is available:

```bash
python3 -B run_checks.py --skip-exhaustive
```

The other modules use only the Python 3.10+ standard library. The reduced run is marked `PASS_SUBSET`, and the omitted module is marked `SKIPPED`; this is not a complete verification result.

## Results and Provenance

Each module creates its own JSON file. The common runner records actual stdout and stderr in `results/logs`, exit codes, Python and NumPy versions, and checksums of all executed modules and JSON results. Paths in the manifest are relative and remain usable after the directory is moved.

Rerunning replaces the stored results with the new results. The saved result set corresponds to the specific sources identified by SHA-256 in the manifest. On an error, the overall status is `FAIL`, and the command exits with a nonzero code.

In the numerical-probability module, the minimality certificate compares the values at N-1 and N with the target threshold using enclosing intervals for logarithms. Small exact boundary cases are checked with rational arithmetic. Reaching a resource limit produces an error rather than an unverified number. The demonstration value obtained with ordinary binary `float` is platform-dependent and is recorded as an observation of that run.

## Scope

Finite computations check specific laws and explicitly stated horizon ranges. Claims about arbitrary horizons and infinite sequences rely on the proofs in the article and mathematical supplement. Parameters in the numerical examples are not estimates of the physical probability of the origin of primary life.
