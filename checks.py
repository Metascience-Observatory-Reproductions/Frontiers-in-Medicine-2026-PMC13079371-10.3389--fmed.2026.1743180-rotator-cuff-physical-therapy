"""Consistency checks on Table_1.csv (the supplementary workbook) and the paper's tables.

Run:  python checks.py        (numpy and scipy; prints the numbered observations quoted in README.md)

Paper values below are transcribed from the article's Tables 1, 2 and 4 (Frontiers in Medicine
2026, 13:1743180). Nothing here changes what replay.py reproduces.
"""

import csv
import math
from pathlib import Path

import numpy as np
from scipy import stats

import replay

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "Table_1.csv", encoding="utf-8")))
G = replay.GROUPS
E, D = G


def col(name, group):
    return np.array([float(r[name]) for r in rows if r["Group"] == group])


def labels(name, group):
    return [r[name] for r in rows if r["Group"] == group]


# --- the paper's Table 1: mean, SD (early, delayed) and the printed p-value -------------------
TABLE1 = {  # column: ((mean_E, sd_E), (mean_D, sd_D), p as printed)
    "BMI":                     ((27.89, 3.15), (28.12, 3.47), "0.482"),
    "PreInjury_UCLA":          ((6.84, 1.43), (6.42, 1.65), "0.041"),
    "Injury_to_Surgery_Weeks": ((5.73, 2.11), (6.38, 2.45), "0.083"),
    "Time_Since_Surgery":      ((4.78, 0.92), (4.89, 1.05), "0.614"),
    "Time_to_PT_Days":         ((8.34, 2.31), (19.42, 3.56), "<0.001"),
    "PT_Sessions_Completed":   ((14.25, 3.64), (11.84, 3.89), "0.004"),
    "Baseline_DASH":           ((46.73, 10.29), (52.19, 11.02), "<0.001"),
}
# Table 1 counts (early, delayed), in the level order of replay.CATEGORICAL
TABLE1_COUNTS = {
    "Occupation":            ([32, 48], [28, 52]),
    "Surgical_Technique":    ([37, 43], [34, 46]),
    "Anchor_Type":           ([45, 35], [42, 38]),
    "Dominant_Arm_Affected": ([51, 29], [47, 33]),
    "Tear_Size":             ([21, 43, 16], [19, 45, 16]),
    "Diabetes":              ([18, 62], [21, 59]),
    "Hypertension":          ([33, 47], [37, 43]),
    "Smoking_History":       ([21, 59], [25, 55]),
}

print("1. Table 1's means are the generator's means; the workbook's own means are not")
gen_hit = data_hit = 0
for c, ((mE, sE), (mD, sD), p) in TABLE1.items():
    gE, gD = replay.NUMERIC[c][E][0], replay.NUMERIC[c][D][0]
    xE, xD = col(c, E).mean(), col(c, D).mean()
    gen_hit += (gE == mE) + (gD == mD)
    data_hit += (round(xE, 2) == mE) + (round(xD, 2) == mD)
    print(f"   {c:25s} Table 1 {mE:6.2f} / {mD:6.2f}   generator {gE:6.2f} / {gD:6.2f}   "
          f"workbook mean {xE:6.2f} / {xD:6.2f}")
print(f"   Table 1 means equal to the generator's mean: {gen_hit} of 14;"
      f" equal to the workbook's own mean (2 decimals): {data_hit} of 14")

print("\n2. The generator's sd against Table 1's two sds")
close = 0
for c, ((mE, sE), (mD, sD), p) in TABLE1.items():
    avg = (sE + sD) / 2
    for g, s in ((E, sE), (D, sD)):
        gs = replay.NUMERIC[c][g][1]
        close += abs(gs - avg) <= 0.05
    print(f"   {c:25s} Table 1 sds {sE:5.2f} / {sD:5.2f} (mean {avg:6.3f})   generator sd "
          f"{replay.NUMERIC[c][E][1]} / {replay.NUMERIC[c][D][1]}   "
          f"workbook sd {col(c, E).std(ddof=1):5.2f} / {col(c, D).std(ddof=1):5.2f}")
print(f"   generator sd within 0.05 of the mean of Table 1's two sds: {close} of 14 blocks"
      " (the exception is Time_to_PT_Days, delayed group: 3.7)")

print("\n3. Table 1's p-values against t-tests on the workbook (Student, two-sided)")
for c, (_, _, p) in TABLE1.items():
    t = stats.ttest_ind(col(c, E), col(c, D))
    print(f"   {c:25s} printed p = {p:7s}  workbook p = {t.pvalue:.3f}")

print("\n4. Group definition: early is <= 14 days to PT, delayed is > 14 days (Methods)")
tE, tD = col("Time_to_PT_Days", E), col("Time_to_PT_Days", D)
print(f"   early-group patients with Time_to_PT_Days > 14: {(tE > 14).sum()} of 80")
print(f"   delayed-group patients with Time_to_PT_Days <= 14: {(tD <= 14).sum()} of 80")

print("\n5. Values outside the scales or types described in the Methods")
ucla = np.concatenate([col("PreInjury_UCLA", g) for g in G])
wk = np.concatenate([col("Injury_to_Surgery_Weeks", g) for g in G])
ses = np.concatenate([col("PT_Sessions_Completed", g) for g in G])
tsu = np.concatenate([col("Time_Since_Surgery", g) for g in G])
tpt = np.concatenate([col("Time_to_PT_Days", g) for g in G])
print(f"   UCLA score, 'range: 1-10': max {ucla.max()}, values above 10: {(ucla > 10).sum()}")
print(f"   Injury_to_Surgery_Weeks below 0: {(wk < 0).sum()} (min {wk.min()})")
print(f"   PT_Sessions_Completed ('number of attended sessions') not a whole number: "
      f"{(ses % 1 != 0).sum()} of {len(ses)}")
print(f"   Time_to_PT_Days ('number of days') not a whole number: {(tpt % 1 != 0).sum()} of {len(tpt)}")
print(f"   Time_Since_Surgery outside the 3-6 month follow-up window: "
      f"{((tsu < 3) | (tsu > 6)).sum()} of {len(tsu)} ({(tsu < 3).sum()} below 3, {(tsu > 6).sum()} above 6)")

print("\n6. Categorical columns: counts against Table 1")
hit = tot = 0
for c, (levels, p) in replay.CATEGORICAL.items():
    for g, tab in zip(G, TABLE1_COUNTS[c]):
        got = [labels(c, g).count(l) for l in levels]
        same = got == tab
        hit += same
        tot += 1
        print(f"   {g:10s} {c:22s} workbook {got}   Table 1 {tab}   {'equal' if same else 'differ'}")
print(f"   equal count vectors: {hit} of {tot} column-groups")

print("\n7. Categorical columns: cut-points the data allow, and how unlikely a threshold pattern is")
U = replay.categorical_uniforms()
log10_chance = 0.0
inside_paper = inside_n = 0
for c, (levels, p) in replay.CATEGORICAL.items():
    for g, tab in zip(G, TABLE1_COUNTS[c]):
        u = U[g][c]
        k = np.array([levels.index(v) for v in labels(c, g)])
        cdf = np.cumsum(p[g])
        counts = np.bincount(k, minlength=len(levels))
        # multinomial number of labelings with these counts: chance that sorting by u gives them in order
        log10_chance -= (math.lgamma(81) - sum(math.lgamma(n + 1) for n in counts)) / math.log(10)
        for j in range(len(levels) - 1):
            lo, hi = u[k <= j].max(), u[k > j].min()
            assert lo < cdf[j] <= hi, (c, g)
            paper = sum(tab[: j + 1]) / 80
            inside = lo < paper <= hi
            inside_paper += inside
            inside_n += 1
            print(f"   {g:10s} {c:22s} cut {j + 1}: data allow ({lo:.4f}, {hi:.4f}]  replay.py uses {cdf[j]:.2f}"
                  f"  Table 1 proportion {paper:.4f} {'inside' if inside else 'outside'}")
print(f"   all 16 column-groups are monotone in the uniforms; chance of that for random labels"
      f" about 10^{log10_chance:.0f}")
print(f"   Table 1 proportions inside the allowed interval: {inside_paper} of {inside_n} cut-points")

print("\n8. Table 2 adherence levels (high >= 15 sessions / moderate 10-14 / low < 10) against the workbook")
for g, tab in ((E, [45, 28, 7]), (D, [31, 29, 20])):
    s = col("PT_Sessions_Completed", g)
    hi = int((s >= 15).sum())
    lo = int((s < 10).sum())
    print(f"   {g:10s} workbook {[hi, 80 - hi - lo, lo]}   Table 2 {tab}")

print("\n9. Counts inside the paper")
t1_tear = [TABLE1_COUNTS["Tear_Size"][0][i] + TABLE1_COUNTS["Tear_Size"][1][i] for i in range(3)]
print(f"   Table 1 tear sizes (small/medium/large), both groups: {t1_tear} = {sum(t1_tear)}")
print(f"   Table 4 tear-size columns: n = 40 + 88 + 36 = {40 + 88 + 36}; age columns: n = 70 + 94 = {70 + 94};"
      " the cohort is 160")

print("\n10. Sensitivity: the numeric blocks need exactly the stream bookkeeping in replay.py")
rs = np.random.RandomState(42)
alt = rs.normal(replay.NUMERIC["BMI"][E][0], 3.3, 80)   # no 182-uniform block in front of BMI
pub = col("BMI", E)
print(f"   BMI (early) drawn straight from the seed: {(np.abs(np.round(alt, 2) - pub) < 5e-9).sum()} of 80 equal")
rs = np.random.RandomState(42)
rs.normal(0, 1, 80)
rs.random_sample(79)
alt = rs.normal(replay.NUMERIC["BMI"][E][0], 3.3, 80)
print(f"   with 79 instead of 80 uniforms in front: {(np.abs(np.round(alt, 2) - pub) < 5e-9).sum()} of 80 equal")

print("\n11. Stream bookkeeping: positions of the numeric blocks in the pure normal stream (seed 42),")
print("    and how many uniform doubles the polar method uses between them")
rs = np.random.RandomState(42)
used = [0]   # uniform doubles consumed after k accepted pairs of normals
n_used = 0
for _ in range(1300):
    while True:
        x1 = 2 * rs.random_sample() - 1
        x2 = 2 * rs.random_sample() - 1
        n_used += 2
        if 0 < x1 * x1 + x2 * x2 < 1:
            break
    used.append(n_used)
BLOCKS = [("Early", "BMI", 138), ("Early", "PreInjury_UCLA", 286), ("Early", "Injury_to_Surgery_Weeks", 366),
          ("Early", "Time_Since_Surgery", 888), ("Early", "Time_to_PT_Days", 968),
          ("Early", "PT_Sessions_Completed", 1048), ("Early", "Baseline_DASH", 1128),
          ("Delayed", "BMI", 1350), ("Delayed", "PreInjury_UCLA", 1492),
          ("Delayed", "Injury_to_Surgery_Weeks", 1572), ("Delayed", "Time_Since_Surgery", 2126),
          ("Delayed", "Time_to_PT_Days", 2206), ("Delayed", "PT_Sessions_Completed", 2286),
          ("Delayed", "Baseline_DASH", 2366)]
prev_end = 0
for grp, c, start in BLOCKS:
    gap = used[start // 2] - used[prev_end // 2]
    # check the positions against the replay: draw the stream and compare to the workbook
    z = np.random.RandomState(42).standard_normal(start + 80)[start:]
    m, s = replay.NUMERIC[c][replay.GROUPS[0] if grp == "Early" else replay.GROUPS[1]]
    ok = (np.abs(np.round(m + s * z, 2) - col(c, replay.GROUPS[0] if grp == "Early" else replay.GROUPS[1])) < 5e-9).all()
    print(f"   {grp:7s} {c:25s} normal positions {start}-{start + 79}  uniforms since previous block: {gap:3d}"
          f"  pure-stream replay equals the workbook: {ok}")
    prev_end = start + 80
