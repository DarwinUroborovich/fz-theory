#!/usr/bin/env python3
"""Exact checks for biased priors and dependent noise in the memory controller.

Run beside memory_controller_checks.py. All probabilities use
Fraction; there is no simulation sampling and no external dependency.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json

import memory_controller_checks as original


def biased_prior_check():
    prior_values = (Q(0), Q(1, 10), Q(2, 5), Q(1, 2), Q(7, 8), Q(1))
    vectors_checked = 0
    cases = []
    for prior in prior_values:
        for trials in range(1, 9):
            optimum = Q(0)
            for actions in product((0, 1), repeat=trials):
                probability = Q(0)
                for g in (0, 1):
                    weight = prior if g else 1 - prior
                    alive = 1
                    for action in actions:
                        alive *= int(action == g)
                    probability += weight * alive
                optimum = max(optimum, probability)
                vectors_checked += 1
            assert optimum == max(prior, 1 - prior)
            memory_probability = Q(0)
            for g, memory in product((0, 1), repeat=2):
                weight = (prior if g else 1 - prior) / 2
                memory_probability += weight * original.simulate_memory(
                    g, memory, (0,) * (3 * trials))[-1][3]
            assert memory_probability == 1
            assert memory_probability - optimum == min(prior, 1 - prior)
            cases.append({"prior_G1": str(prior), "trials": trials,
                          "best_reactive_survival": str(optimum),
                          "memory_survival": str(memory_probability)})
    return {"prior_horizon_cases": len(cases),
            "action_vectors_checked": vectors_checked, "cases": cases}


def correlated_safe_noise_check():
    """Sum every length-9 fault history through the original transition.

    Critical bits are independent with heterogeneous probabilities. Safe
    bits are correlated with G, all critical bits, and their previous safe
    bit. Their conditional probabilities define a normalized joint law.
    Every one of the 512 histories has positive conditional probability.
    """
    prior = Q(2, 5)
    eps = (Q(1, 5), Q(1, 3), Q(1, 4))
    total = Q(0)
    success = Q(0)
    cases = 0
    for g, initial_memory in product((0, 1), repeat=2):
        for flips in product((0, 1), repeat=9):
            critical = tuple(flips[t] for t in (1, 4, 7))
            weight = (prior if g else 1 - prior) / 2
            for bit, probability in zip(critical, eps):
                weight *= probability if bit else 1 - probability
            previous_safe = 0
            for t, bit in enumerate(flips):
                if t % 3 == 1:
                    continue
                probability = Q(1 + ((2 * g + previous_safe + sum(critical) + t) % 4), 5)
                weight *= probability if bit else 1 - probability
                previous_safe = bit
            assert weight > 0
            total += weight
            success += weight * original.simulate_memory(g, initial_memory, flips)[-1][3]
            cases += 1
    expected = Q(1)
    for probability in eps:
        expected *= 1 - probability
    assert total == 1
    assert success == expected == Q(2, 5)
    return {"weighted_trajectories": cases, "horizon": 9,
            "critical_probabilities": [str(value) for value in eps],
            "total_probability": str(total), "survival": str(success)}


def pairwise_counterexample_check():
    triples = tuple((u, v, u ^ v) for u, v in product((0, 1), repeat=2))
    for coordinate in range(3):
        assert sum(item[coordinate] for item in triples) == 2
    for first, second in ((0, 1), (0, 2), (1, 2)):
        assert len({(item[first], item[second]) for item in triples}) == 4
    probability = Q(0)
    for critical in triples:
        flips = [0] * 9
        for t, value in zip((1, 4, 7), critical):
            flips[t] = value
        for g, memory in product((0, 1), repeat=2):
            probability += Q(1, 16) * original.simulate_memory(g, memory, flips)[-1][3]
    assert probability == Q(1, 4) != Q(1, 8)
    return {"pairwise_independent": True, "mutually_independent": False,
            "actual_survival": str(probability), "incorrect_product": "1/8"}


def critical_G_dependence_check():
    """Critical faults may be independent of each other and depend on G."""
    success = Q(0)
    for critical in product((0, 1), repeat=3):
        g = critical[0]
        flips = [g] * 9
        for t, value in zip((1, 4, 7), critical):
            flips[t] = value
        for memory in (0, 1):
            success += Q(1, 16) * original.simulate_memory(g, memory, flips)[-1][3]
    assert success == Q(1, 8)
    return {"G_equals_first_critical_fault": True,
            "critical_faults_mutually_independent": True,
            "survival": str(success), "expected_product": "1/8"}


def main():
    source_path = Path(original.__file__)
    digest = hashlib.sha256(source_path.read_bytes()).hexdigest()
    result = {"status": "PASS", "source_sha256": digest,
              "method": "Exhaustive finite enumeration, exact rational probabilities",
              "biased_prior": biased_prior_check(),
              "correlated_safe_noise": correlated_safe_noise_check(),
              "pairwise_independence_counterexample": pairwise_counterexample_check(),
              "critical_fault_dependence_on_G": critical_G_dependence_check(),
              "scope": "Fixed transition rule and stated finite horizons; exact rational probabilities."}
    destination = Path(__file__).parent / "results" / "memory_prior_noise_checks.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("MEMORY_PRIOR_NOISE_CHECKS_PASSED")
    print("Biased-prior vectors:", result["biased_prior"]["action_vectors_checked"])
    print("Weighted noisy trajectories:", result["correlated_safe_noise"]["weighted_trajectories"])
    print("Result:", destination.name)


if __name__ == "__main__":
    main()
