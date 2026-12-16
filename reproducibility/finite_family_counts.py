#!/usr/bin/env python3
"""Exhaustive three-bit law counts, family saturations, and viability tests.

Requires NumPy. The full set of 8**8 labeled transition tables is constructed.
The sequence counts use a determining finite prefix justified in the supplement.
"""
import itertools
from fractions import Fraction
import numpy as np
from pathlib import Path
import json


def check_counts_and_ensembles():
    print("\n=== 2. ПОЛНЫЙ ПЕРЕБОР 8^8 = 16 777 216 ТАБЛИЦ ===")
    n_total = 8 ** 8
    idx = np.arange(n_total, dtype=np.uint32)
    f = np.zeros((8, n_total), dtype=np.uint8)
    for s in range(8):
        f[s] = (idx >> (3 * s)) & 7

    mask_s_star = (
        (f[3] == 5)
        & (f[5] == 3)
        & ((f[1] & 1) == 0)
        & ((f[7] & 1) == 0)
        & ((f[0] & 1) == 0)
        & ((f[2] & 1) == 0)
        & ((f[4] & 1) == 0)
        & ((f[6] & 1) == 0)
    )
    s_star_idx = idx[mask_s_star]

    even_outs = [0, 2, 4, 6]
    constructive = np.array(
        sorted(
            sum(outs[s] << (3 * s) for s in range(8))
            for outs in itertools.product(
                even_outs, even_outs, even_outs, [5],
                even_outs, [3], even_outs, even_outs
            )
        ),
        dtype=np.uint32,
    )
    assert np.array_equal(s_star_idx, constructive)
    print(f"|C_3| = {n_total}, |S_*| = {len(s_star_idx)}, доля = {Fraction(len(s_star_idx), n_total)}")
    print(f"Совпадение полного перебора и конструктивного списка: {np.array_equal(s_star_idx, constructive)}")

    mask_em_fixed = np.ones(n_total, dtype=bool)
    for s in range(8):
        e_bit = (s >> 2) & 1
        target_em = ((1 - e_bit) << 2) | (e_bit << 1)
        mask_em_fixed &= ((f[s] & 6) == target_em)
    c_em = int(np.sum(mask_em_fixed))
    c_em_s = int(np.sum(mask_em_fixed & mask_s_star))
    print(f"Ансамбль (E'=1-E, M'=E): всего = {c_em}, в S_* = {c_em_s}, доля = {Fraction(c_em_s, c_em)}")

    mask_v0_abs = ((f[0] & 1) == 0) & ((f[2] & 1) == 0) & ((f[4] & 1) == 0) & ((f[6] & 1) == 0)
    c_em_v0 = int(np.sum(mask_em_fixed & mask_v0_abs))
    c_em_v0_s = int(np.sum(mask_em_fixed & mask_v0_abs & mask_s_star))
    print(f"Ансамбль (+ сохр. V=0) : всего = {c_em_v0}, в S_* = {c_em_v0_s}, доля = {Fraction(c_em_v0_s, c_em_v0)}")

    w3_telesc = Fraction(1, 3 * 4)
    mu_s_telesc = w3_telesc * Fraction(len(s_star_idx), n_total)
    mu_hist_telesc = mu_s_telesc * Fraction(2, 8)
    w3_prefix = Fraction(1, 2 ** 3)
    mu_s_prefix = w3_prefix * Fraction(len(s_star_idx), n_total)
    print(f"Вес w_3=1/12: mu(S_*) = {mu_s_telesc}, пары (F, s0 in A) = {mu_hist_telesc}")
    print(f"Вес w_3=2^-3: mu(S_*) = {mu_s_prefix}")
    assert len(s_star_idx) == 4096
    assert (c_em, c_em_s, c_em_v0, c_em_v0_s) == (256, 1, 16, 1)
    counts = {
        "all_laws": n_total, "selected_family_laws": len(s_star_idx),
        "family_fraction": str(Fraction(len(s_star_idx), n_total)),
        "fixed_EM_ensemble": c_em, "fixed_EM_selected": c_em_s,
        "fixed_EM_absorbing_ensemble": c_em_v0,
        "fixed_EM_absorbing_selected": c_em_v0_s,
        "size_weight_one_twelfth_family_mass": str(mu_s_telesc),
        "size_weight_one_twelfth_selected_pair_mass": str(mu_hist_telesc),
    }
    return f, s_star_idx, counts


def check_trajectories_and_interventions(f_all, s_star_idx):
    print("\n=== 3. ТРАЕКТОРИИ И 524 288 СЛУЧАЕВ ВМЕШАТЕЛЬСТВ ===")
    laws = np.array([[(code >> (3 * s)) & 7 for s in range(8)] for code in s_star_idx], dtype=np.int32)

    cyc_trajs = set()
    all_trajs = set()
    for law in laws:
        for s0 in range(8):
            s = s0
            tr = [s]
            for _ in range(8):
                s = int(law[s])
                tr.append(s)
            all_trajs.add(tuple(tr))
            if s0 in (3, 5):
                cyc_trajs.add(tuple(tr))
    print(f"Траекторий на цикле A (из 8192 пар): {len(cyc_trajs)}")
    print(f"Всего бесконечных траекторий в S_* x X (из 32768 пар): {len(all_trajs)}")

    total_cases = 0
    ref_v = {}
    for li, law in enumerate(laws):
        for s0 in range(8):
            for mask in range(16):
                total_cases += 1
                s = s0
                vh = []
                for step in range(4):
                    if (mask >> step) & 1:
                        s ^= 2
                    s = int(law[s])
                    vh.append(s & 1)
                vt = tuple(vh)
                if li == 0:
                    ref_v[(s0, mask)] = vt
                else:
                    assert ref_v[(s0, mask)] == vt
    print(f"Проверено 4-шаговых траекторных случаев: {total_cases} (инвариантность по S_*: True)")

    nu = [Fraction(i + 1, 36) for i in range(8)]
    a = nu[3] + nu[5]
    b = nu[1] + nu[7]
    test_schedules = [
        ("Без вмешательства (eps=0)", [Fraction(0)] * 4),
        ("Однократный rand (eps1=1/2, далее 0)", [Fraction(1, 2), Fraction(0), Fraction(0), Fraction(0)]),
        ("Однократный flip (eps1=1, далее 0)", [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]),
        ("Постоянный flip (eps=1)", [Fraction(1)] * 4),
        ("Повторный rand (eps=1/2)", [Fraction(1, 2)] * 4),
        ("Неоднородные eps_n", [Fraction(2, 7), Fraction(3, 5), Fraction(1, 3), Fraction(4, 9)]),
    ]
    for name, eps in test_schedules:
        vals = []
        for h in [1, 2, 3, 4]:
            p_ex = Fraction(0)
            for s0 in range(8):
                for mask in range(16):
                    pr = Fraction(1)
                    for st in range(4):
                        bit = (mask >> st) & 1
                        pr *= eps[st] if bit else (1 - eps[st])
                    if ref_v[(s0, mask)][h - 1] == 1:
                        p_ex += nu[s0] * pr
            prod_tail = Fraction(1)
            for n in range(1, h):
                prod_tail *= (1 - eps[n])
            p_fo = ((1 - eps[0]) * a + eps[0] * b) * prod_tail
            assert p_ex == p_fo
            vals.append(str(p_ex))
        print(f"  {name:38s}: P_1..P_4 = {', '.join(vals)} (совпадение: True)")

    assert len(cyc_trajs) == 2 and len(all_trajs) == 590
    assert total_cases == 524288
    return {"cycle_sequences": len(cyc_trajs), "all_sequences": len(all_trajs),
            "four_step_path_cases": total_cases,
            "probability_schedules": len(test_schedules)}


def check_symmetries_and_impossibility(f_all, s_star_idx):
    print("\n=== 4. НАСЫЩЕНИЯ СЕМЕЙСТВ И ОГРАНИЧЕНИЕ ВОССТАНОВЛЕНИЯ ПРИ K=3 ===")
    n_total = 8 ** 8
    s_arr = np.array([[(code >> (3 * s)) & 7 for s in range(8)] for code in s_star_idx], dtype=np.uint8)

    def orbit_size(perms):
        seen = set()
        for p in perms:
            p_arr = np.array(p, dtype=np.uint8)
            p_inv = np.argsort(p_arr).astype(np.uint8)
            conj = p_arr[s_arr[:, p_inv]]
            codes = np.zeros(len(conj), dtype=np.uint32)
            for s in range(8):
                codes |= conj[:, s].astype(np.uint32) << (3 * s)
            seen.update(codes.tolist())
        return len(seen)

    z2_perms = [[s ^ m for s in range(8)] for m in range(8)]
    b3_perms = []
    for bp in itertools.permutations([0, 1, 2]):
        for m in range(8):
            perm = []
            for s in range(8):
                bits = [(s >> b) & 1 for b in range(3)]
                ns = sum(((bits[bp[nb]] ^ ((m >> nb) & 1)) << nb) for nb in range(3))
                perm.append(ns)
            b3_perms.append(perm)

    oz2 = orbit_size(z2_perms)
    ob3 = orbit_size(b3_perms)
    in_s8 = np.zeros(n_total, dtype=bool)
    for u in range(8):
        for v in range(u + 1, 8):
            cand = np.where((f_all[u] == v) & (f_all[v] == u))[0]
            oth = [x for x in range(8) if x != u and x != v]
            fo = f_all[oth][:, cand]
            iso = np.all((fo != u) & (fo != v), axis=0)
            cand_iso = cand[iso]
            fo_iso = fo[:, iso]
            bm = np.zeros(len(cand_iso), dtype=np.uint16)
            for r in range(6):
                bm |= (1 << fo_iso[r])
            pc = sum(((bm >> b) & 1) for b in range(8))
            in_s8[cand_iso[pc <= 4]] = True
    os8 = int(np.sum(in_s8))
    print(f"Насыщение (Z_2)^3: {oz2} ({Fraction(oz2, n_total)})")
    print(f"Насыщение B_3    : {ob3} ({Fraction(ob3, n_total)})")
    print(f"Насыщение S_8    : {os8} ({Fraction(os8, n_total)})")

    impossible_verified = True
    for s0 in [1, 3]:
        for s1 in [5, 7]:
            b0, b1 = s0 ^ 2, s1 ^ 2
            cand = np.where((f_all[s0] == s1) & (f_all[s1] == s0))[0]
            fc = f_all[:, cand]
            rec_ok = np.ones(len(cand), dtype=bool)
            for b_st in (b0, b1):
                cur = np.full(len(cand), b_st, dtype=np.uint8)
                in_v = np.ones(len(cand), dtype=bool)
                hit_a = np.zeros(len(cand), dtype=bool)
                for _ in range(5):
                    cur = fc[cur, np.arange(len(cand))]
                    in_v &= ((cur & 1) == 1)
                    hit_a |= ((cur == s0) | (cur == s1)) & in_v
                rec_ok &= (in_v & hit_a)
            rec_laws = cand[rec_ok]
            fv_closed = np.all((f_all[[1, 3, 5, 7]][:, rec_laws] & 1) == 1, axis=0)
            if not np.all(fv_closed):
                impossible_verified = False
    print(f"Восстановление из обеих фаз при K=3 влечёт замкнутость V=1: {impossible_verified}")
    print(f"Мощности пространств |C_K|: K=3 -> {2**(3*2**3)}, K=4 -> {2**(4*2**4)}, K=5 -> 2^{5*2**5}")

    assert (oz2, ob3, os8) == (16384, 49152, 965328)
    assert impossible_verified
    return {
        "bit_polarity_saturation": oz2,
        "cube_symmetry_saturation": ob3,
        "all_state_relabelings_saturation": os8,
        "both_phase_recovery_implies_viability_closure": impossible_verified,
        "scope": "Counts of labeled laws in family saturations, not isomorphism classes.",
    }


def main():
    tables, indices, counts = check_counts_and_ensembles()
    trajectories = check_trajectories_and_interventions(tables, indices)
    symmetries = check_symmetries_and_impossibility(tables, indices)
    result = {"status": "PASS", "counts": counts,
              "trajectories": trajectories, "symmetries": symmetries}
    destination = Path(__file__).parent / "results" / "finite_family_counts.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("FINITE_FAMILY_COUNTS_PASSED")
    print(destination.name)


if __name__ == "__main__":
    main()
