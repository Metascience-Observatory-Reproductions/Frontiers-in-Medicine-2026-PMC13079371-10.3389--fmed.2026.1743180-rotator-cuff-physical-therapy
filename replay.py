"""Regenerate the supplementary Table_1.XLSX of PMC13079371 from np.random.seed(42).

Paper: "Effect of early physical therapy initiation and adherence on functional outcomes after
arthroscopic rotator cuff repair: a prospective observational cohort study", Frontiers in
Medicine 2026, 13:1743180. https://doi.org/10.3389/fmed.2026.1743180

The workbook (transcribed in Table_1.csv) has 160 patients: E1-E80 ("Early PT") and D1-D80
("Delayed PT"). One seeded stream, drawn in order, regenerates:
  - 7 numeric columns x 160 patients = 1,120 cells, as np.random.normal(mean, sd, 80) rounded to
    2 decimals, once per group;
  - 8 categorical columns x 160 patients = 1,280 cells, as np.random.choice(levels, 80, p=...),
    drawn from the same stream between the numeric columns. The probabilities p are not given by
    the paper: they are the 2-decimal values at the middle of the interval the data allow (see
    checks.py, which prints every interval).

Run:  python replay.py      (needs only numpy; exits non-zero if any cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 80
GROUPS = ["Early PT", "Delayed PT"]

# (mean, sd) per numeric column and group. The means equal the values printed in the paper's
# Table 1; the sds are the round values that reproduce the cells (see checks.py).
NUMERIC = {
    "BMI":                     {"Early PT": (27.89, 3.3),  "Delayed PT": (28.12, 3.3)},
    "PreInjury_UCLA":          {"Early PT": (6.84, 1.54),  "Delayed PT": (6.42, 1.54)},
    "Injury_to_Surgery_Weeks": {"Early PT": (5.73, 2.3),   "Delayed PT": (6.38, 2.3)},
    "Time_Since_Surgery":      {"Early PT": (4.78, 1.0),   "Delayed PT": (4.89, 1.0)},
    "Time_to_PT_Days":         {"Early PT": (8.34, 2.9),   "Delayed PT": (19.42, 3.7)},
    "PT_Sessions_Completed":   {"Early PT": (14.25, 3.8),  "Delayed PT": (11.84, 3.8)},
    "Baseline_DASH":           {"Early PT": (46.73, 10.7), "Delayed PT": (52.19, 10.7)},
}
# categorical columns: levels in cut-point order, and p per group
CATEGORICAL = {
    "Occupation":            (["Manual", "Sedentary"],
                              {"Early PT": [0.40, 0.60], "Delayed PT": [0.40, 0.60]}),
    "Surgical_Technique":    (["Single Row", "Double Row"],
                              {"Early PT": [0.45, 0.55], "Delayed PT": [0.46, 0.54]}),
    "Anchor_Type":           (["Metallic", "Bioabsorbable"],
                              {"Early PT": [0.56, 0.44], "Delayed PT": [0.56, 0.44]}),
    "Dominant_Arm_Affected": (["Yes", "No"],
                              {"Early PT": [0.63, 0.37], "Delayed PT": [0.59, 0.41]}),
    "Tear_Size":             (["Small", "Medium", "Large"],
                              {"Early PT": [0.26, 0.56, 0.18], "Delayed PT": [0.26, 0.55, 0.19]}),
    "Diabetes":              (["Yes", "No"],
                              {"Early PT": [0.23, 0.77], "Delayed PT": [0.25, 0.75]}),
    "Hypertension":          (["Yes", "No"],
                              {"Early PT": [0.41, 0.59], "Delayed PT": [0.46, 0.54]}),
    "Smoking_History":       (["Yes", "No"],
                              {"Early PT": [0.26, 0.74], "Delayed PT": [0.31, 0.69]}),
}
# the workbook's column order; every column takes its draws in this order within a group
SHEET_ORDER = ["BMI", "Occupation", "PreInjury_UCLA", "Injury_to_Surgery_Weeks", "Surgical_Technique",
               "Anchor_Type", "Dominant_Arm_Affected", "Tear_Size", "Diabetes", "Hypertension",
               "Smoking_History", "Time_Since_Surgery", "Time_to_PT_Days", "PT_Sessions_Completed",
               "Baseline_DASH"]


def generate():
    """Return {group: {column: array of 80 exact draws or category strings}}."""
    rs = np.random.RandomState(42)
    out = {g: {} for g in GROUPS}
    for g in GROUPS:
        # Two blocks of 80 draws that the workbook does not contain. The stream before BMI
        # advances by 182 uniform doubles, which 80 normal draws then 80 uniform draws account
        # for (Table 1 also reports age and sex; the workbook has neither column).
        rs.normal(0.0, 1.0, N)
        rs.random_sample(N)
        for col in SHEET_ORDER:
            if col in NUMERIC:
                mean, sd = NUMERIC[col][g]
                out[g][col] = rs.normal(mean, sd, N)
            else:
                levels, p = CATEGORICAL[col]
                out[g][col] = rs.choice(levels, N, p=p[g])
    return out


def categorical_uniforms():
    """The uniforms behind every categorical column: the same stream, replayed with
    random_sample() in place of choice(). np.random.choice(p=...) is exactly
    searchsorted(cumsum(p), random_sample(n), side='right')."""
    rs = np.random.RandomState(42)
    u = {g: {} for g in GROUPS}
    for g in GROUPS:
        rs.normal(0.0, 1.0, N)
        rs.random_sample(N)
        for col in SHEET_ORDER:
            if col in NUMERIC:
                mean, sd = NUMERIC[col][g]
                rs.normal(mean, sd, N)
            else:
                u[g][col] = rs.random_sample(N)
    return u


def main():
    rows = list(csv.DictReader(open(HERE / "Table_1.csv", encoding="utf-8")))
    gen = generate()
    by_group = {g: [r for r in rows if r["Group"] == g] for g in GROUPS}
    assert all(len(v) == N for v in by_group.values())

    out, tally = [], {"numeric": [0, 0], "categorical": [0, 0]}
    per_col = {}
    for g in GROUPS:
        for i, r in enumerate(by_group[g]):
            rec = {"Participant_ID": r["Participant_ID"], "Group": g}
            for col in SHEET_ORDER:
                g_val = gen[g][col][i]
                if col in NUMERIC:
                    pub = float(r[col])
                    ok = abs(round(float(g_val), 2) - pub) < 5e-9
                    d = pub - float(g_val)
                    rec[f"{col}_published"] = r[col]
                    rec[f"{col}_generated"] = repr(float(g_val))
                    rec[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
                    kind = "numeric"
                else:
                    ok = str(g_val) == r[col]
                    rec[f"{col}_published"] = r[col]
                    rec[f"{col}_generated"] = str(g_val)
                    rec[f"{col}_diff"] = ""
                    kind = "categorical"
                tally[kind][0] += ok
                tally[kind][1] += 1
                k = per_col.setdefault((col, g), [0, 0])
                k[0] += ok
                k[1] += 1
            out.append(rec)

    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(out[0]))
        w.writeheader()
        w.writerows(out)

    for (col, g), (a, b) in per_col.items():
        print(f"{g:10s} {col:25s} {a} of {b}")
    for kind, (a, b) in tally.items():
        print(f"{kind}: {a} of {b} cells reproduced")
    ok = sum(a for a, _ in tally.values())
    n = sum(b for _, b in tally.values())
    print(f"\n{ok} of {n} cells reproduced ({tally['numeric'][1]} numeric, {tally['categorical'][1]} categorical).")
    return 0 if ok == n else 1


if __name__ == "__main__":
    sys.exit(main())
