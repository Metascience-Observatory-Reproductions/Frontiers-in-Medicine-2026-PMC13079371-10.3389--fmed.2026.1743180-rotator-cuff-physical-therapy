# Reproducing data in "Effect of early physical therapy initiation and adherence on functional outcomes after arthroscopic rotator cuff repair: a prospective observational cohort study" with a random number generator

**Summary**

- All 2,400 patient-level cells of the supplementary workbook `Table_1.XLSX` (160 patients, 15 columns) are reproduced by one NumPy program: `np.random.seed(42)`, then per group `normal(mean, sd, 80)` and `choice(levels, 80, p)` blocks in column order (1,120 numeric, 1,280 categorical).
- The paper presents the 160 patients as a "prospective observational cohort" and does not say any values were simulated.
- The 14 numeric block means equal the group means printed in Table 1; the workbook's own group means equal them in 1 of 14 cases.
- Table 1's p-values and the group definition do not hold in the workbook (observations 3–4).

## Paper

Raizah A., Reddy R. S., Alshahrani M. S., Alyazedi F. M., Alkhamis B. A., Kardm S., Koura G. M.,
Sangadala D. R., Mukherjee D. "Effect of early physical therapy initiation and adherence on
functional outcomes after arthroscopic rotator cuff repair: a prospective observational cohort
study." *Frontiers in Medicine* 2026; 13: 1743180.
[doi:10.3389/fmed.2026.1743180](https://doi.org/10.3389/fmed.2026.1743180) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13079371).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table or Dataset

`Table_1.XLSX` (transcribed in `Table_1.csv`) has one row per patient (E1–E80, D1–D80) with seven
continuous measures (BMI, `PreInjury_UCLA`, `Injury_to_Surgery_Weeks`, `Time_Since_Surgery`,
`Time_to_PT_Days`, `PT_Sessions_Completed`, `Baseline_DASH`) and eight categorical ones. These are
the variables of the paper's Table 1, "Demographic and clinical characteristics of the study
population". The article does not describe the file. It says:

- Abstract: "In this prospective observational cohort study, 160 patients undergoing arthroscopic rotator cuff repair were categorized into early (≤14 days) and delayed (>14 days) PT initiation groups."
- Methods: "Data were recorded in electronic case report forms and cross-verified for accuracy before analysis."
- Data availability: "The datasets presented in this study can be found in online repositories. The names of the repository/repositories and accession number(s) can be found in the article/supplementary material."

No sentence calls any value simulated, synthetic, illustrative or randomly generated. The only sentence on randomness ("was not determined by random allocation", Methods) concerns group assignment.

## Finding

```python
np.random.seed(42)
for group in ("Early PT", "Delayed PT"):                       # 80 patients each, drawn in this order
    np.random.normal(0, 1, 80); np.random.random_sample(80)   # not in the workbook (see Not explained)
    BMI        = np.round(np.random.normal(M["BMI"][group], 3.3, 80), 2)
    Occupation = np.random.choice(["Manual", "Sedentary"], 80, p=[0.40, 0.60])
    UCLA       = np.round(np.random.normal(M["UCLA"][group], 1.54, 80), 2)
    Weeks      = np.round(np.random.normal(M["Weeks"][group], 2.3, 80), 2)
    # 7 choice() blocks: technique, anchor, dominant arm, tear size, diabetes, hypertension, smoking
    # then normal() blocks: time since surgery (sd 1.0), time to PT (2.9 / 3.7), sessions (3.8), DASH (10.7)
```

`replay.py` holds the full recipe.

- **Numeric: 1,120 of 1,120 cells.** Seven columns × two groups, each `normal(mean, sd, 80)` rounded
  to 2 decimals (largest difference 0.005). The 14 means are the values printed in Table 1; the
  sds are round numbers (3.3, 1.54, 2.3, 1.0, 2.9 and 3.7, 3.8, 10.7).
- **Categorical: 1,280 of 1,280 cells.** Eight columns × two groups, each a `choice(levels, 80, p)`
  block from the same stream between the numeric blocks. The probabilities are not printed in the
  paper: `replay.py` uses the 2-decimal value in the middle of the interval the data allow, so they
  are fitted (observation 7).
- No column is derived from another. ID and group take no draws. All blocks are consecutive draws
  of one seed-42 stream (Technical notes).

`python replay.py` rewrites `compare.csv` and prints, last:

    2400 of 2400 cells reproduced (1120 numeric, 1280 categorical).

## Published vs generated values

Patients E1, E80, D1, D80 (numeric columns; generated rounded to 2 decimals). `compare.csv` has all
160 rows, the categorical columns and the unrounded draws.

<table>
<tr><th rowspan="2">Participant_ID</th><th colspan="2">BMI</th><th colspan="2">PreInjury_UCLA</th><th colspan="2">Injury_to_Surgery_Weeks</th><th colspan="2">Time_Since_Surgery</th><th colspan="2">Time_to_PT_Days</th><th colspan="2">PT_Sessions_Completed</th><th colspan="2">Baseline_DASH</th></tr>
<tr><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th></tr>
<tr><td>E1</td><td>30.57</td><td>30.57</td><td>6.61</td><td>6.61</td><td>6.25</td><td>6.25</td><td>5.37</td><td>5.37</td><td>8.22</td><td>8.22</td><td>19.86</td><td>19.86</td><td>46.04</td><td>46.04</td></tr>
<tr><td>E80</td><td>27.11</td><td>27.11</td><td>6.22</td><td>6.22</td><td>7.27</td><td>7.27</td><td>6.58</td><td>6.58</td><td>3.77</td><td>3.77</td><td>11.38</td><td>11.38</td><td>39.64</td><td>39.64</td></tr>
<tr><td>D1</td><td>24.26</td><td>24.26</td><td>5.55</td><td>5.55</td><td>7.06</td><td>7.06</td><td>3.71</td><td>3.71</td><td>24.91</td><td>24.91</td><td>14.82</td><td>14.82</td><td>46.46</td><td>46.46</td></tr>
<tr><td>D80</td><td>27.21</td><td>27.21</td><td>4.49</td><td>4.49</td><td>7.13</td><td>7.13</td><td>5.36</td><td>5.36</td><td>21.13</td><td>21.13</td><td>17.67</td><td>17.67</td><td>55.01</td><td>55.01</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Table 1's means are the generator's means, not the workbook's.** All 14 equal the generator
   means (BMI 27.89 / 28.12). The workbook's own group means differ (BMI 28.39 / 28.31); only 1 of
   14 equals the printed value (delayed `Time_Since_Surgery`, 4.89).
2. **The generator's sds follow Table 1's sds.** In 13 of 14 blocks the sd is within 0.05 of the
   average of Table 1's two sds (UCLA 1.43 and 1.65 → 1.54). The exception is delayed
   `Time_to_PT_Days` (3.7; Table 1 prints 3.56). The workbook's sds differ (UCLA 1.12 / 1.62).
3. **Table 1's p-values do not follow from the workbook.** Student t-tests: BMI p = 0.884 (printed
   0.482), `Time_Since_Surgery` 0.422 (0.614), `Baseline_DASH` 0.008 (<0.001), sessions <0.001 (0.004).
4. **The group definition fails.** 2 early patients have more than 14 days to PT; 6 delayed patients
   have 14 or fewer.
5. **Values outside the Methods' descriptions.** UCLA "range: 1–10": one value is 10.06. One
   `Injury_to_Surgery_Weeks` is −0.34. Sessions and days are counts, yet 159 of 160 of each are not
   whole numbers. 25 of 160 `Time_Since_Surgery` values lie outside the 3–6 month follow-up window.
6. **Categorical counts differ from Table 1.** 3 of 16 column-by-group count vectors equal it. Table 2's
   adherence levels differ too: workbook 41/30/9 and 18/42/20, printed 45/28/7 and 31/29/20.
7. **Each categorical column is a threshold of the stream's uniforms.** Sorting the 80 uniforms
   behind a column orders its labels perfectly in all 16 blocks (chance about 10^-358 for random
   labels with these counts). 13 of the 18 allowed cut-point intervals contain Table 1's printed
   proportion; 5 do not (delayed occupation: 0.35 against 0.3915–0.4015).
8. **Counts inside the paper.** Table 1's tear sizes total 40/88/32 = 160; Table 4's tear-size
   columns total 164 (40, 88, 36), as do its age groups (70 + 94), for a cohort of 160.

## Technical notes

- NumPy legacy `RandomState`, seed 42: `normal()` is the polar method; `choice(p=)` is
  `searchsorted(cumsum(p), random_sample(n), side="right")`.
- In uniform doubles (`checks.py`, item 11), each group has 182 before BMI, 80 between BMI and UCLA,
  560 (7 × 80) between weeks and time since surgery, none between the other numeric columns. In
  normal-stream positions the early blocks start at 138, 286, 366, 888, 968, 1048, 1128 and the
  delayed ones at 1350, 1492, 1572, 2126, 2206, 2286, 2366. The delayed group continues straight
  after the early group's last DASH value.

## Not explained

- **Age and sex.** Table 1 reports both; the workbook has neither. 182 uniform doubles precede each
  group's BMI; 80 normal plus 80 uniform draws account for them, but what they were is not established.
- **Categorical probabilities** are fitted (observation 7); why 5 of 18 differ from Table 1 is unknown.
- **Delayed `Time_to_PT_Days` sd:** 3.7 against Table 1's 3.56.
- **Outcomes.** Follow-up DASH, SPADI, FIM, VAS and range of motion are not in the workbook, so
  Tables 2–4 and the figures could not be compared (apart from Table 2's adherence counts).

## Open checks

- Which "online repositories" the Data availability statement means, and whether the clinical records
  can be compared with this workbook.
- Whether the workbook is the study's data or a placeholder.
- No earlier version (preprint, thesis) turned up in a Europe PMC search of title and authors; not exhaustive.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

Same research group (King Khalid University in each article), read from local folders and READMEs.

- [10.1186/s13018-025-05572-y](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC11829552-10.1186--s13018-025-05572-y-ra-cervical-proprioception): Alkhamis et al., *Cervical proprioception, postural control, and…*, J Orthop Surg Res 2025. Shared: Alkhamis BA, Koura GM, Reddy RS. Seed 0 there.
- [10.1186/s13018-025-05683-6](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC11907991-10.1186--s13018-025-05683-6-hypermobility-lumbar-proprioception): ALMohiza et al., *Exploring the dynamics of stability…*, J Orthop Surg Res 2025. Shared: Reddy RS. Seed 0 there.
- [10.1186/s13018-025-06054-x](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC12254988-10.1186--s13018-025-06054-x-acl-physical-therapy): Alqahtani et al., *Impact of early vs. delayed…*, J Orthop Surg Res 2025. Shared: Kardm S, Alyazedi FM, Reddy RS. Seed 42 there too.
- [10.1371/journal.pone.0298625](https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2024-PMC10871501-10.1371--journal.pone.0298625-hip-oa-raw-data): Alkhamis et al., *Balancing act*, PLOS ONE 2024. Shared: Alkhamis BA, Reddy RS, Alshahrani MS, Koura GM, Mukherjee D. Seed 0 there.
- [10.1371/journal.pone.0323457](https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2025-PMC12161550-10.1371--journal.pone.0323457-cervicocephalic-kinesthesia): Anand et al., *Estimation of cervicocephalic kinesthetic perception…*, PLOS One 2025. Shared: Mukherjee D, Koura GM, Reddy RS. Seed 42 there too.
- [10.3389/fbioe.2025.1622679](https://github.com/Metascience-Observatory-Reproductions/Front-Bioeng-Biotechnol-2025-PMC12457825-10.3389--fbioe.2025.1622679-fibromyalgia-proprioception): Kandakurti et al., *Joint-level proprioceptive deficits and postural…*, Front Bioeng Biotechnol 2025. Shared: Reddy RS, Alkhamis BA, Koura GM, Alyazedi FM, Mukherjee D. Seed 42 there too.
- [10.3389/fbioe.2026.1762965](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Bioengineering-and-Biotechnology-2026-PMC13212489-10.3389--fbioe.2026.1762965-hop-tests): Alhefzi et al., *Gait asymmetry as a determinant…*, Front Bioeng Biotechnol 2026. Shared: Reddy RS, Mukherjee D, Alkhamis BA, Kardm S, Koura GM, Alyazedi FM. Seed 42 there too.
- [10.3389/fmed.2026.1760680](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Medicine-2026-PMC13066311-10.3389--fmed.2026.1760680-tka-asymmetry-raw-data): Koura et al., *Rehabilitation-oriented assessment of functional asymmetry…*, Front Med 2026. Shared: Koura GM, Reddy RS. Seed 42 there too.
- Related flagged paper (no reproduction repo yet): Alkhamis et al., *Neuromotor frailty phenotype and fall…*, Front Med 2026, [doi:10.3389/fmed.2026.1772639](https://doi.org/10.3389/fmed.2026.1772639); shared authors Alkhamis BA, Reddy RS.
- [10.3389/fnagi.2025.1615399](https://github.com/Metascience-Observatory-Reproductions/Front-Aging-Neurosci-2025-PMC12230001-10.3389--fnagi.2025.1615399-t2dm-proprioception-sway): Kardm et al., *Sensorimotor dysfunction and postural instability…*, Front Aging Neurosci 2025. Shared: Kardm S, Alkhamis BA, Reddy RS. Seed 42 there too.
- Related flagged paper (no reproduction repo yet): Alshahrani et al., *Translational insights into pain mechanisms…*, Front Aging Neurosci 2025, [doi:10.3389/fnagi.2025.1656854](https://doi.org/10.3389/fnagi.2025.1656854); shared authors Alshahrani MS, Reddy RS.
- [10.3389/fneur.2025.1601778](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Neurology-2025-PMC12133549-10.3389--fneur.2025.1601778-tdcs-parkinsonism): Reddy et al., *Association between transcranial direct current…*, Front Neurol 2025. Shared: Reddy RS. Seed 42 there too.
- [10.3389/fped.2025.1595125](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Pediatrics-2025-PMC12198138-10.3389--fped.2025.1595125-scoliosis-balance): Koura et al., *Proprioceptive deficits and postural instability…*, Front Pediatr 2025. Shared: Koura GM, Reddy RS, Alshahrani MS. Seed 42 there too.
- [10.3389/fpsyt.2025.1610894](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Psychiatry-2025-PMC12170642-10.3389--fpsyt.2025.1610894-falls-balance-cognition): Alkhamis et al., *Cognition, fear, and falls*, Front Psychiatry 2025. Shared: Alkhamis BA, Alshahrani MS, Koura GM, Mukherjee D, Kardm S, Alyazedi FM, Reddy RS. Seed 42 there too.
- [10.3389/fpubh.2024.1415882](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Public-Health-2024-PMC11416960-10.3389--fpubh.2024.1415882-physiotherapy-older-adults): Reddy et al., *Exploring the impact of physiotherapy…*, Front Public Health 2024. Shared: Reddy RS, Alshahrani MS, Alkhamis BA, Koura GM, Mukherjee D. Seed 0 there.
- [10.3389/fpubh.2025.1497079](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Public-Health-2025-PMC11782224-10.3389--fpubh.2025.1497079-clbp-posture-demographics): Alshahrani et al., *Chronic low back pain and…*, Front Public Health 2025. Shared: Reddy RS. Seed 42 there too.
- Related flagged paper (no reproduction repo yet): Kardm et al., *Whole-body biomechanical and lifestyle predictors…*, Front Public Health 2026, [doi:10.3389/fpubh.2026.1689311](https://doi.org/10.3389/fpubh.2026.1689311); shared authors Kardm S, Reddy RS.
- [10.7717/peerj.17630](https://github.com/Metascience-Observatory-Reproductions/PeerJ-2024-PMC11212628-10.7717--peerj.17630-shoulder-strength-t2dm): Reddy et al., *Shoulder muscle weakness and proprioceptive…*, PeerJ 2024. Shared: Reddy RS, Alshahrani MS, Alkhamis BA, Koura GM, Mukherjee D. Seed 0 there.
- [10.7717/peerj.20372](https://github.com/Metascience-Observatory-Reproductions/PeerJ-2025-PMC12721122-10.7717--peerj.20372-core-endurance-low-back-pain): Reddy et al., *Core muscle endurance and psychosocial…*, PeerJ 2025. Shared: Reddy RS, Alshahrani MS, Alkhamis BA, Koura GM, Mukherjee D, Alyazedi FM. Seed 42 there too.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table_1.XLSX [Sheet1], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(27.89, 3.3, 218)` | — | 138–217 | 80 of 80 |
| F1B2 | Table_1.XLSX [Sheet1], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(28.12, 3.3, 1430)` | — | 1350–1429 | 80 of 80 |
| F1B3 | Table_1.XLSX [Sheet1], column 'PreInjury_UCLA' | `np.random.seed(42)`, then `np.random.normal(6.84, 1.54, 366)` | — | 286–365 | 80 of 80 |
| F1B4 | Table_1.XLSX [Sheet1], column 'PreInjury_UCLA' | `np.random.seed(42)`, then `np.random.normal(6.42, 1.54, 1572)` | — | 1492–1571 | 80 of 80 |
| F1B5 | Table_1.XLSX [Sheet1], column 'Injury_to_Surgery_Weeks' | `np.random.seed(42)`, then `np.random.normal(5.73, 2.3, 446)` | — | 366–445 | 80 of 80 |
| F1B6 | Table_1.XLSX [Sheet1], column 'Injury_to_Surgery_Weeks' | `np.random.seed(42)`, then `np.random.normal(6.38, 2.3, 1652)` | — | 1572–1651 | 80 of 80 |
| F1B7 | Table_1.XLSX [Sheet1], column 'Time_Since_Surgery' | `np.random.seed(42)`, then `np.random.normal(4.78, 1, 968)` | — | 888–967 | 80 of 80 |
| F1B8 | Table_1.XLSX [Sheet1], column 'Time_Since_Surgery' | `np.random.seed(42)`, then `np.random.normal(4.89, 1, 2206)` | — | 2126–2205 | 80 of 80 |
| F1B9 | Table_1.XLSX [Sheet1], column 'Time_to_PT_Days' | `np.random.seed(42)`, then `np.random.normal(8.34, 2.9, 1048)` | — | 968–1047 | 80 of 80 |
| F1B10 | Table_1.XLSX [Sheet1], column 'Time_to_PT_Days' | `np.random.seed(42)`, then `np.random.normal(19.42, 3.7, 2286)` | — | 2206–2285 | 80 of 80 |
| F1B11 | Table_1.XLSX [Sheet1], column 'PT_Sessions_Completed' | `np.random.seed(42)`, then `np.random.normal(14.25, 3.8, 1128)` | — | 1048–1127 | 80 of 80 |
| F1B12 | Table_1.XLSX [Sheet1], column 'PT_Sessions_Completed' | `np.random.seed(42)`, then `np.random.normal(11.84, 3.8, 2366)` | — | 2286–2365 | 80 of 80 |
| F1B13 | Table_1.XLSX [Sheet1], column 'Baseline_DASH' | `np.random.seed(42)`, then `np.random.normal(46.73, 10.7, 1208)` | — | 1128–1207 | 80 of 80 |
| F1B14 | Table_1.XLSX [Sheet1], column 'Baseline_DASH' | `np.random.seed(42)`, then `np.random.normal(52.19, 10.7, 2446)` | — | 2366–2445 | 80 of 80 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `Table_1.csv` | the workbook `Table_1.XLSX`, transcribed with its own column names (160 patients) |
| `replay.py` | regenerates every cell with NumPy, writes `compare.csv`, exits non-zero on any mismatch |
| `checks.py` | the numbered supporting observations |
| `compare.csv` | published, generated and diff for every cell |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | the workbook and the article XML, for local reference (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The author(s) declared that financial support was received for this work and/or its publication. This work was funded by Deanship of Research and Graduate Studies, King Khalid University: grant number: GRP.2/336/46."
