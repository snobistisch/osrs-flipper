# December 2026 — held-out period, the repository's own run

Output of `python3 -m backtest run --period holdout --method policy_x30 --method policy_before` on 17 November – 1 December 2026 (bank 20m, members), made after the pre-registered run in [`holdout.md`](holdout.md). Same model, same fortnight; the decision moments of each bank history lie 10 to 35 minutes from those of that run, because the two seed the offset differently. With the same moments the two give the same numbers to the gp. The `vs random` columns are empty because `random` was not run.


### active — holdout period, bank 20.0m, 4 segments, 636 decisions

Fill rule `strict_0.10`:

| method | bank gp/h [95% CI] | patient | gp/slot-h | gp/1m-cap-h | roi | win | loss | fill | done | p5 flip | max DD | slots | deployed | offers/day | vs random [95% CI] | p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| policy_x30 | 21.9k [18.1k .. 25.8k] | 26.1k | 2.7k | 2.8k | 1.26% | 83% | 6% | 89% | 36% | -0.91% | 1.42% | 100% | 48% | 51.8 | — | — |
| policy_before | 10.9k [4.9k .. 17.4k] | 28.3k | 1.4k | 1.5k | 0.49% | 74% | 15% | 89% | 28% | -3.36% | 3.84% | 99% | 45% | 70.9 | — | — |

Fill rule `touch_0.10`:

| method | bank gp/h [95% CI] | patient | gp/slot-h | gp/1m-cap-h | roi | win | loss | fill | done | p5 flip | max DD | slots | deployed | offers/day | vs random [95% CI] | p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| policy_x30 | 28.1k [23.4k .. 33.2k] | 31.5k | 3.6k | 3.8k | 1.38% | 88% | 5% | 93% | 46% | 0.00% | 1.03% | 100% | 47% | 58.1 | — | — |
| policy_before | 21.4k [14.7k .. 27.4k] | 35.3k | 2.8k | 3.2k | 0.85% | 81% | 11% | 93% | 37% | -2.98% | 3.00% | 99% | 43% | 74.5 | — | — |

Bank gp/h under every fill assumption (rule_capture):

| method | strict_0.03 | strict_0.10 | strict_0.30 | touch_0.03 | touch_0.10 | touch_0.30 |
|---|---|---|---|---|---|---|
| policy_x30 | 6.4k | 21.9k | 40.3k | 10.0k | 28.1k | 52.5k |
| policy_before | -1.1k | 10.9k | 33.7k | 448 | 21.4k | 46.6k |

### overnight — holdout period, bank 20.0m, 4 segments, 26 decisions

Fill rule `strict_0.10`:

| method | bank gp/h [95% CI] | patient | gp/slot-h | gp/1m-cap-h | roi | win | loss | fill | done | p5 flip | max DD | slots | deployed | offers/day | vs random [95% CI] | p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| policy_x30 | 6.9k [5.2k .. 8.7k] | 7.6k | 1.2k | 1.7k | 3.02% | 80% | 5% | 86% | 24% | -0.18% | 0.07% | 95% | 35% | 11.4 | — | — |
| policy_before | 3.8k [-693 .. 8.0k] | 12.9k | 541 | 315 | 0.51% | 65% | 21% | 87% | 15% | -3.98% | 1.69% | 100% | 75% | 16.0 | — | — |

Fill rule `touch_0.10`:

| method | bank gp/h [95% CI] | patient | gp/slot-h | gp/1m-cap-h | roi | win | loss | fill | done | p5 flip | max DD | slots | deployed | offers/day | vs random [95% CI] | p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| policy_x30 | 8.5k [6.5k .. 10.3k] | 9.1k | 1.4k | 1.9k | 3.07% | 85% | 5% | 90% | 33% | 0.00% | 0.04% | 95% | 35% | 11.5 | — | — |
| policy_before | 5.6k [758 .. 10.2k] | 15.0k | 794 | 465 | 0.69% | 68% | 22% | 91% | 18% | -4.25% | 1.53% | 100% | 75% | 16.0 | — | — |

Bank gp/h under every fill assumption (rule_capture):

| method | strict_0.03 | strict_0.10 | strict_0.30 | touch_0.03 | touch_0.10 | touch_0.30 |
|---|---|---|---|---|---|---|
| policy_x30 | 2.8k | 6.9k | 11.4k | 3.4k | 8.5k | 12.9k |
| policy_before | -592 | 3.8k | 10.7k | -5 | 5.6k | 12.7k |

### profit — holdout period, bank 20.0m, 4 segments, 77 decisions

Fill rule `strict_0.10`:

| method | bank gp/h [95% CI] | patient | gp/slot-h | gp/1m-cap-h | roi | win | loss | fill | done | p5 flip | max DD | slots | deployed | offers/day | vs random [95% CI] | p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| policy_x30 | 18.1k [14.8k .. 21.8k] | 20.6k | 2.3k | 1.5k | 2.10% | 88% | 6% | 94% | 37% | -1.54% | 0.69% | 100% | 85% | 13.9 | — | — |
| policy_before | 9.0k [2.3k .. 15.8k] | 17.1k | 1.1k | 591 | 1.38% | 66% | 21% | 88% | 14% | -5.80% | 3.20% | 100% | 92% | 12.0 | — | — |

Fill rule `touch_0.10`:

| method | bank gp/h [95% CI] | patient | gp/slot-h | gp/1m-cap-h | roi | win | loss | fill | done | p5 flip | max DD | slots | deployed | offers/day | vs random [95% CI] | p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| policy_x30 | 21.6k [18.1k .. 25.6k] | 23.8k | 2.8k | 1.8k | 2.35% | 91% | 6% | 97% | 43% | -0.39% | 0.35% | 100% | 85% | 14.4 | — | — |
| policy_before | 12.9k [6.3k .. 19.4k] | 21.0k | 1.5k | 854 | 1.87% | 74% | 19% | 93% | 17% | -4.85% | 3.50% | 100% | 92% | 12.2 | — | — |

Bank gp/h under every fill assumption (rule_capture):

| method | strict_0.03 | strict_0.10 | strict_0.30 | touch_0.03 | touch_0.10 | touch_0.30 |
|---|---|---|---|---|---|---|
| policy_x30 | 5.4k | 18.1k | 37.8k | 6.8k | 21.6k | 42.8k |
| policy_before | -945 | 9.0k | 30.7k | 1.3k | 12.9k | 40.9k |

#### active / policy_x30 — calibration under `strict_0.10`

| predicted P(full trip) | offers | mean predicted | observed |
|---|---|---|---|
| 80%-90% | 646 | 81% | 34% |
| 90%-100% | 41 | 96% | 66% |

Calibration error 46.0%. Finished within own P50/P80/P90: 6% / 22% / 28% (targets 50 / 80 / 90). Realised 7.0m of 9.4m predicted gp (74%).

#### active / policy_x30 — calibration under `touch_0.10`

| predicted P(full trip) | offers | mean predicted | observed |
|---|---|---|---|
| 80%-90% | 724 | 81% | 45% |
| 90%-100% | 46 | 95% | 74% |

Calibration error 35.4%. Finished within own P50/P80/P90: 12% / 34% / 42% (targets 50 / 80 / 90). Realised 8.9m of 10.2m predicted gp (87%).

#### active / policy_before — calibration under `strict_0.10`

| predicted P(full trip) | offers | mean predicted | observed |
|---|---|---|---|
| 80%-90% | 890 | 81% | 27% |
| 90%-100% | 50 | 96% | 44% |

Calibration error 53.4%. Finished within own P50/P80/P90: 7% / 25% / 27% (targets 50 / 80 / 90). Realised 3.5m of 11.7m predicted gp (30%).

#### active / policy_before — calibration under `touch_0.10`

| predicted P(full trip) | offers | mean predicted | observed |
|---|---|---|---|
| 80%-90% | 937 | 81% | 36% |
| 90%-100% | 50 | 95% | 62% |

Calibration error 44.4%. Finished within own P50/P80/P90: 12% / 35% / 37% (targets 50 / 80 / 90). Realised 6.8m of 12.3m predicted gp (55%).

#### overnight / policy_x30 — calibration under `strict_0.10`

| predicted P(full trip) | offers | mean predicted | observed |
|---|---|---|---|
| 20%-40% | 55 | 39% | 9% |
| 40%-60% | 26 | 50% | 8% |
| 60%-80% | 37 | 69% | 30% |
| 80%-90% | 16 | 87% | 38% |
| 90%-100% | 14 | 95% | 86% |

Calibration error 34.4%. Finished within own P50/P80/P90: 3% / 13% / 20% (targets 50 / 80 / 90). Realised 2.2m of 1.1m predicted gp (197%).

#### overnight / policy_x30 — calibration under `touch_0.10`

| predicted P(full trip) | offers | mean predicted | observed |
|---|---|---|---|
| 20%-40% | 53 | 39% | 13% |
| 40%-60% | 26 | 50% | 15% |
| 60%-80% | 38 | 69% | 39% |
| 80%-90% | 16 | 87% | 50% |
| 90%-100% | 16 | 95% | 94% |

Calibration error 26.7%. Finished within own P50/P80/P90: 3% / 17% / 27% (targets 50 / 80 / 90). Realised 2.6m of 1.1m predicted gp (238%).

#### overnight / policy_before — calibration under `strict_0.10`

| predicted P(full trip) | offers | mean predicted | observed |
|---|---|---|---|
| 20%-40% | 57 | 39% | 4% |
| 40%-60% | 47 | 51% | 6% |
| 60%-80% | 48 | 70% | 21% |
| 80%-90% | 29 | 86% | 28% |
| 90%-100% | 27 | 94% | 30% |

Calibration error 47.5%. Finished within own P50/P80/P90: 1% / 9% / 13% (targets 50 / 80 / 90). Realised 1.2m of 9.9m predicted gp (12%).

#### overnight / policy_before — calibration under `touch_0.10`

| predicted P(full trip) | offers | mean predicted | observed |
|---|---|---|---|
| 20%-40% | 57 | 39% | 5% |
| 40%-60% | 47 | 51% | 9% |
| 60%-80% | 48 | 70% | 23% |
| 80%-90% | 29 | 86% | 28% |
| 90%-100% | 27 | 94% | 41% |

Calibration error 44.6%. Finished within own P50/P80/P90: 2% / 11% / 16% (targets 50 / 80 / 90). Realised 1.8m of 9.9m predicted gp (18%).

#### profit / policy_x30 — calibration under `strict_0.10`

| predicted P(full trip) | offers | mean predicted | observed |
|---|---|---|---|
| 20%-40% | 13 | 39% | 0% |
| 40%-60% | 21 | 52% | 0% |
| 60%-80% | 44 | 71% | 20% |
| 80%-90% | 40 | 86% | 55% |
| 90%-100% | 61 | 95% | 57% |

Calibration error 41.0%. Finished within own P50/P80/P90: 9% / 28% / 33% (targets 50 / 80 / 90). Realised 5.6m of 6.1m predicted gp (92%).

#### profit / policy_x30 — calibration under `touch_0.10`

| predicted P(full trip) | offers | mean predicted | observed |
|---|---|---|---|
| 20%-40% | 12 | 39% | 0% |
| 40%-60% | 22 | 51% | 0% |
| 60%-80% | 45 | 70% | 24% |
| 80%-90% | 42 | 85% | 57% |
| 90%-100% | 64 | 95% | 69% |

Calibration error 35.2%. Finished within own P50/P80/P90: 12% / 35% / 39% (targets 50 / 80 / 90). Realised 6.7m of 6.4m predicted gp (104%).

#### profit / policy_before — calibration under `strict_0.10`

| predicted P(full trip) | offers | mean predicted | observed |
|---|---|---|---|
| 20%-40% | 24 | 39% | 0% |
| 40%-60% | 33 | 51% | 0% |
| 60%-80% | 49 | 70% | 10% |
| 80%-90% | 22 | 85% | 32% |
| 90%-100% | 26 | 94% | 35% |

Calibration error 53.7%. Finished within own P50/P80/P90: 3% / 11% / 12% (targets 50 / 80 / 90). Realised 2.8m of 19.3m predicted gp (14%).

#### profit / policy_before — calibration under `touch_0.10`

| predicted P(full trip) | offers | mean predicted | observed |
|---|---|---|---|
| 20%-40% | 22 | 39% | 0% |
| 40%-60% | 34 | 52% | 0% |
| 60%-80% | 52 | 70% | 15% |
| 80%-90% | 24 | 85% | 38% |
| 90%-100% | 24 | 94% | 38% |

Calibration error 50.9%. Finished within own P50/P80/P90: 5% / 14% / 15% (targets 50 / 80 / 90). Realised 4.0m of 19.6m predicted gp (20%).
