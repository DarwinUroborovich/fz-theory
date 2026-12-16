#!/usr/bin/env python3
"""Exact finite checks for the FZ memory and recovery models.

Python 3.10+ standard library only. No network, external service, or random
simulation. Analytical proofs for arbitrary horizons accompany this program.
Run: python3 memory_controller_checks.py
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product
from pathlib import Path
import json


ALIVE_CYCLE = frozenset((3, 5))
ALIVE_OFF_CYCLE = frozenset((1, 7))
DEAD_STATES = (0, 2, 4, 6)
FREE_ROWS = (0, 1, 2, 4, 6, 7)


def all_old_family_laws():
    for outputs in product(DEAD_STATES, repeat=6):
        law = [0] * 8
        law[3], law[5] = 5, 3
        for row, output in zip(FREE_ROWS, outputs):
            law[row] = output
        yield tuple(law)


def old_survival(law, initial_state, flips):
    state = initial_state
    for flip in flips:
        # State code is 4E + 2M + V; toggling M changes bit 1 only.
        state = law[state ^ (2 if flip else 0)]
    return bool(state & 1)


def check_old_family_pathwise():
    horizon = 4
    histories = tuple(product((0, 1), repeat=horizon))
    count = 0
    law_count = 0
    for law in all_old_family_laws():
        law_count += 1
        for initial in range(8):
            for flips in histories:
                expected = (
                    ((initial in ALIVE_CYCLE and flips[0] == 0)
                     or (initial in ALIVE_OFF_CYCLE and flips[0] == 1))
                    and not any(flips[1:])
                )
                assert old_survival(law, initial, flips) == expected
                count += 1
    assert law_count == 4096
    assert count == 4096 * 8 * 2**horizon
    representative = next(all_old_family_laws())
    assert old_survival(representative, 1, (1, 0, 0, 0))
    assert not old_survival(representative, 1, (1, 1))
    return {
        "qualifying_laws": law_count,
        "all_start_states": 8,
        "all_flip_histories_length": horizon,
        "path_cases": count,
        "single_flip_from_B_survives": True,
        "repeated_flip_from_B_dead_after_two_steps": True,
    }


def flip_history_probability(flips, epsilon):
    value = Fraction(1)
    for flip in flips:
        value *= epsilon if flip else (1 - epsilon)
    return value


def check_old_repeated_probability():
    representative = next(all_old_family_laws())
    priors = {
        "cycle": {3: Fraction(1, 2), 5: Fraction(1, 2)},
        "all_states": {s: Fraction(1, 8) for s in range(8)},
        "off_cycle_alive": {1: Fraction(1, 2), 7: Fraction(1, 2)},
        "nonuniform": {0: Fraction(1, 6), 1: Fraction(1, 3), 3: Fraction(1, 2)},
    }
    epsilons = tuple(Fraction(i, 4) for i in range(5))
    count = 0
    examples = []
    for name, prior in priors.items():
        a = sum((p for s, p in prior.items() if s in ALIVE_CYCLE), Fraction())
        b = sum((p for s, p in prior.items() if s in ALIVE_OFF_CYCLE), Fraction())
        for horizon in range(1, 7):
            for epsilon in epsilons:
                observed = sum(
                    (p * flip_history_probability(flips, epsilon)
                     for s, p in prior.items()
                     for flips in product((0, 1), repeat=horizon)
                     if old_survival(representative, s, flips)),
                    Fraction(),
                )
                expected = ((1 - epsilon) * a + epsilon * b) * (1 - epsilon) ** (horizon - 1)
                assert observed == expected
                if epsilon == Fraction(1, 2):
                    assert observed == (a + b) / 2**horizon
                count += 1
                if horizon in (1, 2, 4) and epsilon in (Fraction(1, 2), Fraction(1)):
                    examples.append({"prior": name, "horizon": horizon,
                                     "flip_probability": str(epsilon), "survival": str(observed)})
    return {"exact_probability_cases": count, "examples": examples}


def observe(g, phase):
    """The agent sees a bit or None; the environmental phase is hidden."""
    return g if phase == 0 else None


def memory_transition(state, flip=0):
    """State (G, phase, M, V), fault BEFORE action and memory update.

    One stored bit is the controller's only persistent memory. The action is
    the possibly corrupted stored bit. A currently visible environmental bit
    overwrites memory at the end of the same transition.
    """
    g, phase, memory, alive = state
    corrupted = memory ^ flip
    observation = observe(g, phase)
    action = corrupted
    next_alive = int(bool(alive) and (phase != 1 or action == g))
    next_memory = corrupted if observation is None else observation
    return g, (phase + 1) % 3, next_memory, next_alive


def simulate_memory(g, initial_memory, flips):
    state = (g, 0, initial_memory, 1)
    states = [state]
    for flip in flips:
        state = memory_transition(state, flip)
        states.append(state)
    return states


def check_perfect_memory_and_reactive_class():
    # All phase-hidden deterministic stationary reactive policies: outputs
    # for observations 0, 1, None. All must pass the same first trial with
    # probability exactly 1/2 under the uniform hidden bit.
    policies = tuple(product((0, 1), repeat=3))
    deterministic_values = []
    for policy in policies:
        successes = 0
        for g in (0, 1):
            phase, alive = 0, 1
            for _ in range(12):
                observation = observe(g, phase)
                action = policy[2 if observation is None else observation]
                alive = int(bool(alive) and (phase != 1 or action == g))
                phase = (phase + 1) % 3
            successes += alive
        value = Fraction(successes, 2)
        assert value == Fraction(1, 2)
        deterministic_values.append(str(value))

    memory_initial_cases = 0
    for g, memory in product((0, 1), repeat=2):
        states = simulate_memory(g, memory, (0,) * 30)
        assert all(state[3] == 1 for state in states)
        assert all(state[2] == g for state in states[1:])
        memory_initial_cases += 1

    # A time-dependent reactive controller and any fixed seed independent
    # of G induce a bit sequence at trial times. Every seed can thus be
    # checked by its deterministic action vector; mixtures are convex.
    vector_cases = 0
    max_values = []
    for trials in range(1, 9):
        values = []
        for actions in product((0, 1), repeat=trials):
            value = Fraction(sum(all(action == g for action in actions) for g in (0, 1)), 2)
            assert value in (Fraction(), Fraction(1, 2))
            values.append(value)
            vector_cases += 1
        assert max(values) == Fraction(1, 2)
        max_values.append({"trials": trials, "maximum_reactive_survival": str(max(values))})

    return {"phase_hidden_reactive_stationary_policies": len(policies),
            "stationary_values": deterministic_values,
            "memory_initial_states_checked": memory_initial_cases,
            "memory_horizon_transitions": 30,
            "reactive_action_vectors_checked": vector_cases,
            "reactive_maxima": max_values,
            "controller_memory_states": 2,
            "closed_joint_states": 24,
            "minimal_stored_bits_for_perfect_success": 1}


def check_randomized_reactive_probabilities():
    count = 0
    for trials in range(1, 7):
        for theta in (Fraction(i, 4) for i in range(5)):
            value = sum(
                (Fraction(1, 2) * flip_history_probability(actions, theta)
                 for g in (0, 1)
                 for actions in product((0, 1), repeat=trials)
                 if all(action == g for action in actions)),
                Fraction(),
            )
            expected = (theta**trials + (1 - theta)**trials) / 2
            assert value == expected <= Fraction(1, 2)
            count += 1
    # One shared independent fair seed gives a constant sequence; fresh
    # fair samples give a different survival law despite equal marginals.
    shared = Fraction(1, 2)
    fresh = Fraction(1, 2) ** 4
    assert shared != fresh
    return {"fresh_random_exact_cases": count,
            "four_trials_shared_fair_seed_survival": str(shared),
            "four_trials_fresh_fair_draws_survival": str(fresh)}


def check_arbitrary_fault_histories():
    trials = 4
    horizon = 3 * trials
    cases = 0
    survivors = 0
    safe_histories = 0
    for flips in product((0, 1), repeat=horizon):
        predicted = not any(flips[t] for t in range(1, horizon, 3))
        if predicted:
            safe_histories += 1
        for g, memory in product((0, 1), repeat=2):
            states = simulate_memory(g, memory, flips)
            assert bool(states[-1][3]) == predicted
            # Every refresh installs the true bit, whatever corruption was
            # present immediately before it.
            for t in range(0, horizon, 3):
                assert states[t + 1][2] == g
            cases += 1
            survivors += states[-1][3]
    assert safe_histories == 2 ** (2 * trials)
    assert survivors == 4 * safe_histories
    return {"trials": trials, "horizon_transitions": horizon,
            "all_binary_fault_histories": 2**horizon,
            "all_history_and_initial_state_cases": cases,
            "safe_histories": safe_histories,
            "surviving_cases": survivors,
            "pathwise_rule": "V_(3K)=1 iff D_(3j+1)=0 for every j=0,...,K-1"}


def check_stochastic_fault_formula():
    count = 0
    examples = []
    for trials in range(1, 7):
        for epsilon in (Fraction(i, 4) for i in range(5)):
            value = sum((flip_history_probability(errors, epsilon)
                         for errors in product((0, 1), repeat=trials)
                         if not any(errors)), Fraction())
            assert value == (1 - epsilon) ** trials
            count += 1
            if epsilon in (Fraction(0), Fraction(1, 4)):
                examples.append({"trials": trials, "critical_flip_probability": str(epsilon),
                                 "survival": str(value)})
    return {"exact_probability_cases": count, "examples": examples}


def check_exact_recovery_basin():
    invariant = []
    basin = []
    delays = {}
    for g, phase, memory, alive in product((0, 1), range(3), (0, 1), (0, 1)):
        state = (g, phase, memory, alive)
        is_invariant = alive == 1 and memory == g
        predicted_basin = alive == 1 and (phase != 1 or memory == g)
        trajectory = [state]
        for _ in range(5):
            trajectory.append(memory_transition(trajectory[-1]))
        hits = [t for t, item in enumerate(trajectory) if item[3] == 1 and item[2] == g]
        assert bool(hits) == predicted_basin
        if is_invariant:
            invariant.append(state)
            assert all(item[3] == 1 and item[2] == g for item in trajectory)
        if predicted_basin:
            basin.append(state)
            assert min(hits) <= 2
            delays[str(state)] = min(hits)
    assert len(invariant) == 6 and len(basin) == 10
    return {"all_joint_states_checked": 24, "invariant_regime_states": 6,
            "exact_viable_recovery_basin_states": 10,
            "maximum_recovery_transitions": 2, "return_times": delays}


def check_recovery_timing():
    # Example: corruption just before action at t=2.
    flips = [0] * 7
    flips[2] = 1
    states = simulate_memory(1, 0, flips)
    assert states[2][2] == 1       # before fault
    assert states[3][2] == 0       # remains wrong after 2 -> 3
    assert states[4][2] == 1       # refreshed during 3 -> 4
    assert all(state[3] for state in states)

    summaries = []
    for error_time in (3, 4, 5):
        flips = [0] * 10
        flips[error_time] = 1
        states = simulate_memory(0, 0, flips)
        first_correct_after = next(t for t in range(error_time + 1, len(states)) if states[t][2] == 0)
        alive_at_recovery = bool(states[first_correct_after][3])
        phase = error_time % 3
        assert first_correct_after - error_time == {0: 1, 1: 3, 2: 2}[phase]
        assert alive_at_recovery == (phase != 1)
        summaries.append({"error_time": error_time, "error_phase": phase,
                          "memory_recovery_time": first_correct_after,
                          "transitions_from_fault": first_correct_after - error_time,
                          "viable_recovery": alive_at_recovery})
    return {"example_error_time": 2, "example_memory_recovery_time": 4,
            "example_transitions_from_fault": 2,
            "refresh_transitions_used": 1,
            "example_trace": [dict(t=t, G=s[0], phase=s[1], M=s[2], V=s[3])
                                     for t, s in enumerate(simulate_memory(1, 0, (0, 0, 1, 0, 0)))],
            "phase_cases": summaries}


def main():
    result = {
        "version": "Finite memory controller",
        "status": "PASS",
        "method": "Exhaustive finite enumeration and exact rational arithmetic; no Monte Carlo.",
        "scope": "Functional controlled finite models, not primary life, consciousness, MSCP, or physical realization.",
        "three_bit_model_pathwise": check_old_family_pathwise(),
        "three_bit_model_repeated_interventions": check_old_repeated_probability(),
        "memory_gap": check_perfect_memory_and_reactive_class(),
        "reactive_randomness": check_randomized_reactive_probabilities(),
        "arbitrary_faults": check_arbitrary_fault_histories(),
        "stochastic_critical_faults": check_stochastic_fault_formula(),
        "exact_recovery_basin": check_exact_recovery_basin(),
        "recovery_timing": check_recovery_timing(),
        "proof_boundary": "The finite checks cover the reported horizons. Inductive proofs in the manuscript establish arbitrary finite horizons.",
    }
    destination = Path(__file__).parent / "results" / "memory_controller_checks.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('MEMORY_CONTROLLER_CHECKS_PASSED')
    print('Three-bit law path cases:', result['three_bit_model_pathwise']['path_cases'])
    print('Controller fault cases:', result['arbitrary_faults']['all_history_and_initial_state_cases'])
    print('Result:', destination.name)


if __name__ == '__main__':
    main()
