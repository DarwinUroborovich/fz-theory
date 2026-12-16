#!/usr/bin/env python3
"""Finite checks for recovery buffers, memory overwrites, and mutual information.

Python 3.10+, standard library only. Exact rational arithmetic for
probabilities; Decimal at 70 digits for the Shannon-information example.
No exhaustive enumeration of all 8**8 transition tables is performed.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

STATES = tuple(range(8))
LIVE = (1, 3, 5, 7)
DEAD = (0, 2, 4, 6)
A = (3, 5)


def survives(law, initial, flips):
    s = initial
    for flip in flips:
        s = law[s ^ (2 * flip)]
    return s & 1


def recovery_while_viable(law, initial, target):
    s = initial
    seen = set()
    while s not in target:
        if not (s & 1) or s in seen:
            return False
        seen.add(s)
        s = law[s]
    return True


def recovery_k3():
    cases = []
    checked = 0
    for m0, m1 in product((0, 1), repeat=2):
        a0, a1 = 2*m0+1, 4+2*m1+1
        b0, b1 = a0 ^ 2, a1 ^ 2
        valid = []
        for out0, out1 in product(STATES, repeat=2):
            law = [0]*8
            law[a0], law[a1] = a1, a0
            law[b0], law[b1] = out0, out1
            ok = all(recovery_while_viable(law, b, (a0, a1))
                     for b in (b0, b1))
            if ok:
                assert all(law[s] & 1 for s in LIVE)
                valid.append((out0, out1))
            checked += 1
        assert len(valid) == 8
        cases.append({
            "cycle": [a0, a1],
            "recovering_rows_for_flipped_states": len(valid),
            "laws_with_arbitrary_dead_rows": len(valid)*8**4,
            "laws_with_absorbing_dead_sector": len(valid)*4**4,
        })

    # Recovery for both alive phases need not imply Delta=0 for dead starts
    # unless the dead sector is absorbing.
    law = [0]*8
    law[3], law[5], law[1], law[7] = 5, 3, 3, 5
    law[0], law[2] = 3, 0
    assert all(recovery_while_viable(law, s ^ 2, A) for s in A)
    normal = survives(law, 0, (0,))
    flipped = survives(law, 0, (1,))
    assert normal == 1 and flipped == 0
    delayed = [0]*8
    delayed[3], delayed[5], delayed[1], delayed[7] = 5, 3, 7, 5
    assert all(recovery_while_viable(delayed, s ^ 2, A) for s in A)
    cycle_normal = Q(sum(delayed[s] in A for s in A), 2)
    cycle_flipped = Q(sum(delayed[s ^ 2] in A for s in A), 2)
    assert cycle_normal-cycle_flipped == Q(1,2)
    return {
        "status": "PASS",
        "local_row_assignments_checked": checked,
        "cases": cases,
        "scope": "A is a genuine two-cycle; Delta=0 for all viable starts.",
        "nonabsorbing_dead_start_counterexample": {
            "law": law, "initial_state": 0, "normal": normal,
            "single_flip": flipped, "Delta": normal-flipped,
        },
        "if_only_set_invariance_is_required": {
            "possible_permutations_on_A": 2,
            "recovering_laws_for_fixed_A": 2*8*8**4,
        },
        "different_success_criterion_counterexample": {
            "law": delayed, "initial_distribution": "uniform on A",
            "success_set": "A, rather than all V=1 states",
            "normal_one_step": str(cycle_normal),
            "flipped_one_step": str(cycle_flipped),
            "cycle_membership_Delta": str(cycle_normal-cycle_flipped),
            "viability_Delta": "0",
        },
    }


def k4_step(state, flip=0):
    e, m, w, v = state
    m ^= flip
    if not v:
        return (1-e, e, 0, 0)
    if m != e:
        return (1-e, e, 1, 1)
    if w:
        return (1-e, e, 0, 1)
    return (1-e, e, 0, 0)


def recovery_k4():
    cycle = {(0, 1, 1, 1), (1, 0, 1, 1)}
    for initial in cycle:
        first = k4_step(initial, 1)
        assert first[2:] == (0, 1) and first not in cycle
        assert k4_step(first, 0) in cycle
        assert k4_step(first, 1)[3] == 0
    trajectories = 0
    for horizon in range(9):
        for errors in product((0, 1), repeat=horizon):
            predicted = int(all(not (x and y)
                                for x, y in zip(errors, errors[1:])))
            for initial in cycle:
                state = initial
                for error in errors:
                    state = k4_step(state, error)
                assert state[3] == predicted
                trajectories += 1

    # Exact iid-noise survival recurrence, verified by enumeration.
    probability_cases = 0
    for eps in (Q(0), Q(1, 5), Q(1, 2), Q(4, 5), Q(1)):
        previous_two, previous = Q(1), Q(1)
        for horizon in range(1, 9):
            direct = Q(0)
            for errors in product((0, 1), repeat=horizon):
                weight = Q(1)
                state = (0, 1, 1, 1)
                for error in errors:
                    weight *= eps if error else 1-eps
                    state = k4_step(state, error)
                direct += weight*state[3]
            expected = (Q(1) if horizon == 1 else
                        (1-eps)*previous + eps*(1-eps)*previous_two)
            assert direct == expected
            if horizon > 1:
                previous_two, previous = previous, direct
            probability_cases += 1
    return {
        "status": "PASS", "trajectories": trajectories,
        "horizons": "0 through 8", "iid_probability_cases": probability_cases,
        "pathwise_rule": "survival iff the flip sequence has no adjacent ones",
        "iid_recurrence": "P0=P1=1; Pn=(1-eps)P(n-1)+eps(1-eps)P(n-2)",
        "interpretation": "A local recovery buffer; no reactive-class superiority proved.",
    }


def overwrite_distribution(law, initial_distribution, probabilities):
    distribution = dict(enumerate(initial_distribution))
    for q in probabilities:
        following = {s: Q(0) for s in STATES}
        for s, weight in distribution.items():
            for bit, prob in ((0, 1-q), (1, q)):
                altered = (s & ~2) | (bit << 1)
                following[law[altered]] += weight*prob
        distribution = following
    assert sum(distribution.values()) == 1
    return sum(distribution[s] for s in LIVE)


def overwrite_formula(nu, probabilities):
    alpha, beta = nu[1]+nu[3], nu[5]+nu[7]
    first, second = Q(1), Q(1)
    for n, q in enumerate(probabilities, 1):
        first *= q if n % 2 else 1-q
        second *= 1-q if n % 2 else q
    return alpha*first + beta*second


def biased_overwrites():
    laws = (
        (0, 0, 0, 5, 0, 3, 0, 0),
        (2, 4, 6, 5, 0, 3, 2, 6),
        (6, 2, 0, 5, 4, 3, 6, 4),
    )
    schedules = []
    for h in range(1, 7):
        schedules.extend((q,)*h for q in (Q(0), Q(1,4), Q(1,2), Q(3,4), Q(1)))
        schedules.append((Q(1,7), Q(2,5), Q(3,4), Q(1), Q(0), Q(2,3))[:h])
        schedules.append(tuple(Q(n % 2) for n in range(1, h+1)))
    cases = 0
    for law in laws:
        assert law[3] == 5 and law[5] == 3
        assert all(law[s] in DEAD for s in STATES if s not in A)
        for s in STATES:
            nu = tuple(Q(int(i == s)) for i in STATES)
            for qs in schedules:
                direct = overwrite_distribution(law, nu, qs)
                assert direct == overwrite_formula(nu, qs)
                cases += 1

    nu = tuple(Q(int(s == 3)) for s in STATES)
    odd_best = overwrite_distribution(laws[0], nu, (Q(2,3),)*3)
    odd_fair = overwrite_distribution(laws[0], nu, (Q(1,2),)*3)
    assert odd_best == Q(4,27) > odd_fair == Q(1,8)
    assert overwrite_distribution(laws[0], nu, (Q(1), Q(0), Q(1))) == 1

    # Arbitrary correlated schedules: extremum occurs at a deterministic
    # vector. Exhausting deterministic vectors suffices by linearity.
    vectors = 0
    priors = (
        tuple(Q(1,8) for _ in STATES),
        tuple(Q(s+1,36) for s in STATES),
        tuple(Q(int(s==3)) for s in STATES),
        tuple(Q(3,4) if s==3 else Q(1,4) if s==5 else Q(0) for s in STATES),
    )
    for nu in priors:
        alpha, beta = nu[1]+nu[3], nu[5]+nu[7]
        for h in range(1, 7):
            maximum = Q(0)
            for bits in product((0,1), repeat=h):
                qs = tuple(Q(bit) for bit in bits)
                direct = overwrite_distribution(laws[0], nu, qs)
                r_first = int(bits == tuple(n % 2 for n in range(1,h+1)))
                r_second = int(bits == tuple(1-(n % 2) for n in range(1,h+1)))
                assert direct == alpha*r_first + beta*r_second
                maximum = max(maximum, direct)
                vectors += 1
            assert maximum == max(alpha,beta)
    return {
        "status": "PASS", "point_mass_law_schedule_cases": cases,
        "deterministic_schedule_vectors": vectors,
        "odd_horizon_counterexample": {
            "h": 3, "initial_state": 3, "q": "2/3",
            "survival": str(odd_best), "fair_survival": str(odd_fair),
        },
        "general_schedule_optimum": "max(alpha,beta), if the entire vector is independent of S0",
    }


def information_check():
    with localcontext() as ctx:
        ctx.prec = 70
        log2 = lambda x: x.ln()/Decimal(2).ln()
        correct = Decimal(5)/2 - Decimal(3)/2*log2(Decimal(3))
        joint = {(0,0): Q(1,2), (0,1): Q(1,4), (1,0): Q(1,4)}
        pe = {0: Q(3,4), 1: Q(1,4)}
        pm = dict(pe)
        direct = Decimal(0)
        for (e,m), p in joint.items():
            ratio = p/(pe[e]*pm[m])
            dp = Decimal(p.numerator)/Decimal(p.denominator)
            dr = Decimal(ratio.numerator)/Decimal(ratio.denominator)
            direct += dp*log2(dr)
        assert abs(direct-correct) < Decimal("1e-60")
        assert correct > 0
        return {
            "status": "PASS",
            "correct_expression": "5/2 - (3/2)*log2(3)",
            "correct_value": str(correct),
            "functional_contrast_under_rand": "0",
            "scope": "I or Delta I alone do not determine the functional contrast; no claim of orthogonality.",
        }


def main():
    result = {
        "scope": "Finite recovery and information checks; general proofs are in the mathematical supplement.",
        "k3_recovery": recovery_k3(),
        "k4_recovery_buffer": recovery_k4(),
        "biased_overwrites": biased_overwrites(),
        "mutual_information": information_check(),
    }
    output = Path(__file__).parent / "results" / "recovery_information_checks.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print("RECOVERY_INFORMATION_CHECKS_PASSED")
    print(output.name)


if __name__ == "__main__":
    main()
