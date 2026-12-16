#!/usr/bin/env python3
"""Exact checks for interventions, dependent faults, and observational equivalence.

Only standard-library arithmetic. This file complements, rather than repeats,
the complete table enumeration in finite_family_counts.py.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json


def decode(s):
    return (s >> 2) & 1, (s >> 1) & 1, s & 1


def original_law(s):
    e, m, v = decode(s)
    return 4 * (1 - e) + 2 * e + v * int(m != e)


def observationally_equal_law(s):
    e, m, v = decode(s)
    return 4 * (1 - e) + 2 * e + v


def history(law, initial, horizon=12):
    states = [initial]
    for _ in range(horizon):
        states.append(law(states[-1]))
    return tuple(states)


def survival(law, initial, errors):
    state = initial
    for error in errors:
        state = law(state ^ (2 * error))
    return state & 1


def observational_nonidentifiability():
    rows = []
    for s in (3, 5):
        equal = history(original_law, s) == history(observationally_equal_law, s)
        assert equal
        base = survival(original_law, s, (0,))
        first_flip_original = survival(original_law, s, (1,))
        first_flip_alternative = survival(observationally_equal_law, s, (1,))
        assert (base, first_flip_original, first_flip_alternative) == (1, 0, 1)
        rows.append({"initial": s, "unperturbed_histories_equal": equal,
                     "flip_survival_original": first_flip_original,
                     "flip_survival_alternative": first_flip_alternative})
    pair_mass = Q(1, 12) * Q(4**6, 8**8) * Q(2, 8)
    observed_mass = Q(1, 12) * Q(8**6, 8**8) * Q(2, 8)
    assert pair_mass == Q(1, 196608)
    assert observed_mass == Q(1, 3072)
    assert observed_mass / pair_mass == 64
    return {"rows": rows, "restricted_pair_mass": str(pair_mass),
            "full_preimage_mass_of_two_histories": str(observed_mass),
            "ratio": 64,
            "scope": "Full three-bit state histories with K=3 retained"}


def adaptive_first_error():
    states = (1, 3, 5, 7)
    actual = sum(Q(1, 4) * survival(original_law, s, (int(s in (1, 7)),))
                 for s in states)
    a = b = eps = Q(1, 2)
    naive = (1 - eps) * a + eps * b
    assert actual == 1 and naive == Q(1, 2)
    return {"actual": str(actual), "unjustified_factorization": str(naive)}


def individual_independence_is_not_joint():
    # Eta1 and Eta2 are independent fair bits; the A/B label is their parity.
    # Each eta is independent of S0 individually, but their vector is not.
    cases = []
    total = Q(0)
    for eta1, eta2 in product((0, 1), repeat=2):
        initial = 1 if eta1 ^ eta2 else 3
        cases.append((initial, eta1, eta2))
        total += Q(1, 4) * survival(original_law, initial, (eta1, eta2))
    assert len({(s, e1) for s, e1, e2 in cases}) == 4
    assert len({(s, e2) for s, e1, e2 in cases}) == 4
    assert len({(e1, e2) for s, e1, e2 in cases}) == 4
    naive = Q(1, 4)
    assert total == Q(1, 2) != naive
    return {"pairwise_independence_of_S0_eta1_eta2": True,
            "joint_independence": False, "actual_survival": str(total),
            "unjustified_factorization": str(naive)}


def arbitrary_joint_pathwise_identity():
    total_cases = 0
    for horizon in range(1, 7):
        for s in range(8):
            for errors in product((0, 1), repeat=horizon):
                expected = int(
                    ((s in (3, 5) and errors[0] == 0) or
                     (s in (1, 7) and errors[0] == 1))
                    and not any(errors[1:])
                )
                assert survival(original_law, s, errors) == expected
                total_cases += 1
    return {"cases": total_cases, "horizons": [1, 6], "status": "PASS"}


def unequal_initial_masses():
    priors = [tuple(Q(int(s == point)) for s in range(8)) for point in range(8)]
    priors.append(tuple(Q(2**s, 255) for s in range(8)))
    cases = 0
    weighted_paths = 0
    for prior in priors:
        assert sum(prior) == 1
        a = prior[3] + prior[5]
        b = prior[1] + prior[7]
        for horizon in range(1, 7):
            schedules = [
                (Q(0),) * horizon,
                (Q(1),) * horizon,
                (Q(1, 2),) * horizon,
                tuple((Q(1, 5), Q(1, 3), Q(1, 4))[j % 3] for j in range(horizon)),
            ]
            for eps in schedules:
                total = Q(0)
                surviving = Q(0)
                for s in range(8):
                    if prior[s] == 0:
                        continue
                    for errors in product((0, 1), repeat=horizon):
                        weight = prior[s]
                        for eta, risk in zip(errors, eps):
                            weight *= risk if eta else 1 - risk
                        total += weight
                        surviving += weight * survival(original_law, s, errors)
                        weighted_paths += 1
                formula = (1 - eps[0]) * a + eps[0] * b
                for risk in eps[1:]:
                    formula *= 1 - risk
                assert total == 1
                assert surviving == formula
                cases += 1
    return {
        "prior_count": len(priors), "parameter_cases": cases,
        "weighted_paths": weighted_paths,
        "nontrivial_prior": "nu(s)=2^s/255",
        "a": "40/255", "b": "130/255",
        "noise_schedules": "all0, all1, all1/2, cycle(1/5,1/3,1/4)",
        "status": "PASS",
    }


def decimal_precision_check():
    values = {}
    for precision in (50, 100, 120, 220, 500, 700):
        with localcontext() as ctx:
            ctx.prec = precision
            values[precision] = (
                Decimal(1) - (Decimal(1) - Decimal("1e-100")) ** Decimal("1e100")
            )
    with localcontext() as ctx:
        ctx.prec = 220
        assert values[220] == +values[500] == +values[700]
    with localcontext() as ctx:
        ctx.prec = 730
        error = abs(values[220] - values[700])
        assert error < Decimal("5e-221")
    assert values[50] == 0
    return {
        "p": "1e-100", "N": "1e100", "prec50": str(values[50]),
        "prec220_matches_prec500_and_700_rounded_to220": True,
        "absolute_error_vs_prec700": f"{error:.15E}",
        "conclusion": (
            "The 220-digit calculation with exact decimal operands matches "
            "the 500- and 700-digit reference calculations rounded to 220 digits."
        ),
    }


def main():
    result = {
        "status": "PASS",
        "observational_nonidentifiability": observational_nonidentifiability(),
        "adaptive_first_error": adaptive_first_error(),
        "individual_independence": individual_independence_is_not_joint(),
        "pathwise_identity": arbitrary_joint_pathwise_identity(),
        "unequal_initial_masses": unequal_initial_masses(),
        "decimal_precision": decimal_precision_check(),
        "scope": "Finite checks and numerical comparisons; analytic proofs are in the mathematical supplement.",
    }
    out = Path(__file__).parent / "results" / "intervention_checks.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("INTERVENTION_CHECKS_PASSED")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
