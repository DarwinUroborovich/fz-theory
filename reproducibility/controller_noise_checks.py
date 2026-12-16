#!/usr/bin/env python3
"""Finite exact checks of memory horizons, noisy optimal control, and recovery.

Standard library only. Run:
    python3 controller_noise_checks.py

The JSON is written in results/. Finite tests are not proofs of
arbitrary horizons or infinite products; their scope is recorded explicitly.
"""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json


BITS = (0, 1)


def step(state, pre=0, post=0):
    """One original pi-star transition, optionally with a post-write flip."""
    g, phase, memory, alive = state
    observed = g if phase == 0 else None
    corrupted = memory ^ pre
    action = corrupted
    next_memory = observed if observed is not None else corrupted
    return (
        g,
        (phase + 1) % 3,
        next_memory ^ post,
        alive * int(phase != 1 or action == g),
    )


def horizons_and_basin():
    trajectories = 0
    horizon_checks = 0
    for errors in product(BITS, repeat=12):
        for g, memory in product(BITS, repeat=2):
            state = (g, 0, memory, 1)
            for horizon in range(13):
                trials = (horizon + 1) // 3
                expected = int(all(errors[3*j + 1] == 0 for j in range(trials)))
                assert state[3] == expected
                horizon_checks += 1
                if horizon < 12:
                    state = step(state, errors[horizon])
            trajectories += 1

    states = set(product(BITS, (0, 1, 2), BITS, BITS))
    invariant = {s for s in states if s[3] == 1 and s[2] == s[0]}
    basin = {s for s in states if s[3] == 1 and (s[1] != 1 or s[2] == s[0])}
    assert len(states) == 24 and len(invariant) == 6 and len(basin) == 10
    assert {s for s in states if step(s)[3] == 1} == basin
    assert {s for s in states if step(step(s)) in invariant} == basin
    assert {step(s) for s in invariant} == invariant
    assert {step(step(s)) for s in basin} == invariant
    return {
        "trajectories": trajectories,
        "horizon_checks": horizon_checks,
        "horizons": "0 through 12 inclusive",
        "state_count": len(states),
        "invariant_count": len(invariant),
        "basin_count": len(basin),
        "status": "PASS",
    }


def optimum_two_trials():
    """Exhaust all 4096 effective controllers for two independent trials.

    Off-trial errors are zero here. A controller is specified by:
      e0(g), h0(m), b(m), e1(g,m), h1(m).
    b incorporates both memory updates between first action and second read;
    their composition is an arbitrary unary map. No extra state is available.
    A randomized controller is a convex mixture, hence cannot beat this max.
    This check does not cover arbitrary correlated off-trial noise.
    """
    unary = tuple(product(BITS, repeat=2))
    binary = tuple(product(BITS, repeat=4))
    outcomes = tuple(product(BITS, repeat=3))  # G, first flip, second flip
    success_masks = set()
    controllers = 0
    for e0, h0, between, e1, h1 in product(unary, unary, unary, binary, unary):
        success = []
        for g, first_error, second_error in outcomes:
            first_input = e0[g] ^ first_error
            first_action = h0[first_input]
            carried_memory = between[first_input]
            second_input = e1[2*g + carried_memory] ^ second_error
            second_action = h1[second_input]
            success.append(int(first_action == g and second_action == g))
        success_masks.add(tuple(success))
        controllers += 1
    assert controllers == 4096

    cases = 0
    priors = (Q(0), Q(1, 5), Q(1, 2), Q(4, 5), Q(1))
    epsilons = (Q(0), Q(1, 4), Q(1, 2), Q(3, 4), Q(1))
    for prior, eps0, eps1 in product(priors, epsilons, epsilons):
        weights = []
        for g, first_error, second_error in outcomes:
            weight = prior if g else 1 - prior
            weight *= eps0 if first_error else 1 - eps0
            weight *= eps1 if second_error else 1 - eps1
            weights.append(weight)
        assert sum(weights) == 1
        maximum = max(sum(w * indicator for w, indicator in zip(weights, mask))
                      for mask in success_masks)
        formula = max(prior, 1 - prior,
                      max(eps0, 1-eps0) * max(eps1, 1-eps1))
        assert maximum == formula, (prior, eps0, eps1, maximum, formula)
        cases += 1
    return {
        "controllers": controllers,
        "distinct_success_masks": len(success_masks),
        "parameter_cases": cases,
        "noise_scope": "mutually independent critical flips; all other flips zero",
        "status": "PASS",
    }


def counterexample_correlated_safe_errors():
    """A correlated-noise example demonstrates why freshness is necessary.

    Z_j are independent fair bits, independent of G.
    D_(3j)=D_(3j+1)=Z_j, D_(3j+2)=0. Thus critical flips are mutually
    independent and independent of G, but they are not fresh given past noise.
    The noncritical flip conveys predictive information about the next flip.

    Policy: action=corrupted memory; on a read, write G XOR corrupted memory;
    on a blank observation, write zero. Initial memory is zero.
    """
    rows = []
    for trials in range(1, 7):
        successes = 0
        base_successes = 0
        paths = 0
        for g in BITS:
            for latent in product(BITS, repeat=trials):
                state = (g, 0, 0, 1)
                base_state = state
                for t in range(3*trials):
                    phase = t % 3
                    error = latent[t//3] if phase in (0, 1) else 0
                    _, _, memory, alive = state
                    corrupted = memory ^ error
                    action = corrupted
                    next_memory = g ^ corrupted if phase == 0 else 0
                    state = (g, (phase+1) % 3, next_memory,
                             alive * int(phase != 1 or action == g))
                    base_state = step(base_state, error)
                successes += state[3]
                base_successes += base_state[3]
                paths += 1
        exact = Q(successes, paths)
        base_exact = Q(base_successes, paths)
        claimed_upper = max(Q(1, 2), Q(1, 2)**trials)
        assert exact == 1 > claimed_upper
        assert base_exact == Q(1, 2)**trials
        rows.append({
            "trials": trials,
            "equiprobable_paths": paths,
            "counterexample_survival": str(exact),
            "bound_without_freshness": str(claimed_upper),
            "original_pi_star_survival": str(base_exact),
        })
    return {"status": "COUNTEREXAMPLE_CONFIRMED", "cases": rows}


def mixed_timing():
    trajectories = 0
    surviving = 0
    for bits in product(BITS, repeat=12):
        pre, post = bits[:6], bits[6:]
        expected = int(all(post[3*j] == pre[3*j+1] for j in range(2)))
        for g, memory in product(BITS, repeat=2):
            state = (g, 0, memory, 1)
            for t in range(6):
                state = step(state, pre[t], post[t])
            assert state[3] == expected
            trajectories += 1
            surviving += state[3]

    # Each location can cause failure, while two flips in one cycle cancel.
    for post_read, pre_trial, expected in ((0, 0, 1), (1, 0, 0), (0, 1, 0), (1, 1, 1)):
        state = step((0, 0, 0, 1), post=post_read)
        state = step(state, pre=pre_trial)
        assert state[3] == expected

    # Independent mixed noise: verify probability by weighted simulation.
    read_post = (Q(1, 5), Q(1, 7))
    trial_pre = (Q(1, 3), Q(1, 4))
    weighted_survival = Q(0)
    total_weight = Q(0)
    for g, memory in product(BITS, repeat=2):
        initial_weight = (Q(4, 5) if g else Q(1, 5)) * Q(1, 2)
        for errors in product(BITS, repeat=4):
            weight = initial_weight
            state = (g, 0, memory, 1)
            for j in range(2):
                post_error, pre_error = errors[2*j:2*j+2]
                weight *= read_post[j] if post_error else 1-read_post[j]
                weight *= trial_pre[j] if pre_error else 1-trial_pre[j]
                # Safe errors deliberately depend on G and the critical bits.
                state = step(state, pre=g ^ pre_error, post=post_error)
                state = step(state, pre=pre_error, post=g)
                state = step(state, pre=g ^ post_error, post=pre_error)
            total_weight += weight
            weighted_survival += weight * state[3]
    expected_probability = Q(1)
    for a, b in zip(read_post, trial_pre):
        expected_probability *= (1-a)*(1-b) + a*b
    assert total_weight == 1
    assert weighted_survival == expected_probability
    return {
        "trajectories": trajectories,
        "surviving_trajectories": surviving,
        "weighted_mixed_survival": str(weighted_survival),
        "status": "PASS",
    }


def conditional_hazards():
    """Chain rule with dependence; no independence of critical flips assumed."""
    examples = []
    for trials in range(1, 8):
        eps = Q(1, 3)
        # Every critical flip equals one shared Bernoulli(eps) latent Z.
        distribution = {
            (0,) * trials: 1 - eps,
            (1,) * trials: eps,
        }
        probability = Q(1)
        hazards = []
        for j in range(trials):
            prefix_mass = sum(w for errors, w in distribution.items()
                              if not any(errors[:j]))
            failure_mass = sum(w for errors, w in distribution.items()
                               if not any(errors[:j]) and errors[j])
            assert prefix_mass > 0
            hazard = failure_mass / prefix_mass
            hazards.append(hazard)
            probability *= 1 - hazard
        direct = distribution[(0,) * trials]
        assert probability == direct == 1 - eps
        assert hazards == [eps] + [Q(0)] * (trials-1)
        assert eps * trials == sum(
            sum(w for errors, w in distribution.items() if errors[j])
            for j in range(trials))
        examples.append({"trials": trials, "survival": str(direct),
                         "hazards": [str(h) for h in hazards]})

    # Also check a law with dependent but not identical coordinates.
    law = {bits: Q(1 + sum((j+1)*b for j, b in enumerate(bits)))
           for bits in product(BITS, repeat=5)}
    total = sum(law.values())
    law = {bits: weight/total for bits, weight in law.items()}
    probability = Q(1)
    for j in range(5):
        prefix = sum(w for bits, w in law.items() if not any(bits[:j]))
        failing = sum(w for bits, w in law.items() if not any(bits[:j]) and bits[j])
        probability *= 1 - failing/prefix
        direct = sum(w for bits, w in law.items() if not any(bits[:j+1]))
        assert probability == direct
    return {"status": "PASS", "shared_error_cases": examples,
            "additional_dependent_law_support": len(law)}


def product_examples_and_one_bit_filter():
    nonsummable = Q(1)
    summable = Q(1)
    for n in range(1, 41):
        nonsummable *= 1 - Q(1, n+1)
        summable *= 1 - Q(1, (n+1)**2)
        assert nonsummable == Q(1, n+1)
        assert summable == Q(n+2, 2*(n+1))
    # This is an estimation example, not a claim about the full survival task.
    # One stored noisy observation and one new noisy observation, prior 4/5.
    # OR is a valid one-bit update that uses both old and new information.
    prior, eta = Q(4, 5), Q(1, 10)
    accuracy = Q(0)
    for g, e_old, e_new in product(BITS, repeat=3):
        weight = prior if g else 1-prior
        weight *= eta if e_old else 1-eta
        weight *= eta if e_new else 1-eta
        old_memory, new_observation = g ^ e_old, g ^ e_new
        estimate = old_memory | new_observation
        accuracy += weight * int(estimate == g)
    assert accuracy == Q(477, 500) > 1-eta
    return {
        "finite_product_checks_each": 40,
        "nonsummable_example": "epsilon_j=1/(j+2), product_N=1/(N+1), limit=0",
        "summable_example": "epsilon_j=1/(j+2)^2, product_N=(N+2)/(2*(N+1)), limit=1/2",
        "one_bit_OR_filter_accuracy": str(accuracy),
        "single_noisy_observation_accuracy": str(1-eta),
        "status": "PASS",
    }


def main():
    results = {
        "scope": "Independent finite verification; infinite claims require analytic proofs.",
        "horizons_and_basin": horizons_and_basin(),
        "independent_optimum_two_trials": optimum_two_trials(),
        "freshness_counterexample": counterexample_correlated_safe_errors(),
        "mixed_pre_post_timing": mixed_timing(),
        "conditional_hazards": conditional_hazards(),
        "product_examples_and_filter": product_examples_and_one_bit_filter(),
    }
    destination = Path(__file__).parent / "results" / "controller_noise_checks.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("CONTROLLER_NOISE_CHECKS_PASSED")
    print(destination.name)


if __name__ == "__main__":
    main()
