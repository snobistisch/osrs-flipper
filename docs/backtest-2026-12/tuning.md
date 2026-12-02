# December 2026 — tuning period

Raw tables of the December 2026 backtest runs behind the addendum in
[`../audit-2026-11.md`](../audit-2026-11.md#addendum-december-2026). Same
simulator, bank (20m, members) and six fill assumptions as the November run.
Only `policy_before` (here `before`) and the shipped policy (here `new`, the
repo's `policy_x30`) exist as methods in the repository; every other variant
was run once from a throw-away driver on top of `backtest/` and is described
here so the tables can be read.

Columns of the first table per strategy: bank gp/h under `strict`/`touch`
(`s`/`t`) at a 3%, 10% and 30% share, their mean and their minimum. The two
detail tables give, under one assumption, bank gp/h, the same with unsold
stock valued patiently, the share of offers that won, lost, bought anything
and completed, the 5th-percentile return per offer, the largest drawdown,
slots used, bank deployed, and the paired day-bootstrap difference against
the named baseline with its one-sided p.

| name | what it is |
|---|---|
| `x00`, `x15`, `x30`, `x50` | the policy of commit `00ce239` on the regular grid, sized on the queue share, 15%, 30% (`large`) or 50% of crossing volume |
| `live_x30`, `live_before` | the same at 30%, but reading the newest 365 *traded* 5-minute buckets, as the live tool did |
| `before` | `x30` under its own name: the repo's `policy_before` |
| `long72`, `long168`, `long336` | `x30` plus a second replay on that many 1-hour buckets (`_x00`, `_x15`: at that order size; `live_long…`: on the traded-bucket series) |
| `hist48`, `hist72` | `x30` reading 48 or 72 hours of 5-minute buckets (not available from the live API) |
| `deep90`, `deep180` | `x30` deep-checking 90 or 180 rows instead of 45 |
| `rp4`, `rp10` | the replay chooses among 4 or 10 further price pairs |
| `tw50`, `tw100` | Away / Max profit ranked on replayed profit per slot-hour to the power 0.5 or 1 |
| `pro_bXeY` | Max profit buying for X hours with a deadline of Y, planner and simulator alike |
| `pro_simN` | Max profit as planned, unsold stock sold off at N hours instead of 24 |
| `act_exitN`, `act_bXeY` | Active with the planner's replay *and* the simulator on a sell deadline of N hours (buying for 2, or X) |
| `act_simonlyN` | Active as planned; only the simulator leaves the sell listed until N hours after placing |
| `act_lowvol` | Active with Max profit's volume floor (20 units/h) |
| `away_liqN` | Away with planner and simulator on an N-hour selling window |
| `away_simonlyN`, `…_simN` | Away as planned; only the simulator leaves the sell listed for N hours after the return |
| `away_nodip`, `away_1win`, `away_roi3`, `away_roi15` | Away without bids under the touch, with one buy limit, with a 0.3% or 1.5% ROI floor |
| `new` | the shipped policy at `large`: regular grid, a week of hourly evidence for Max profit and Away, sells left listed 12 h (Active) / 16 h after the return (Away) |
| `new_only_evidence`, `new_only_patience` | `new` with only the one or the other part |
| `new_x00`, `new_x15` | `new` at order size `careful` / `balanced` |


## Full tuning period, 10 October – 17 November 2026 (final code)

### Max profit and Away

```text
=== overnight — 11 segments, 73 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
live_before           -4.2k     -418     6.5k    -3.1k     2.0k     9.7k     1.7k    -4.2k
before                -3.9k     -410     7.0k    -3.0k     3.1k    11.4k     2.4k    -3.9k
new                    2.1k     6.7k    11.2k     3.2k     9.0k    13.4k     7.6k     2.1k
new_only_evidence      -211     3.3k     8.4k      588     5.4k    10.9k     4.7k     -211
new_only_patience       814     4.7k    10.2k     2.0k     6.4k    14.2k     6.4k      814
new_x00                2.2k     3.7k     4.3k     2.8k     4.3k     4.9k     3.7k     2.2k
new_x15                2.5k     6.2k     8.7k     3.4k     7.7k    10.1k     6.4k     2.5k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  live_before                     -418   11.2k   61%   23%   84%   12%  -5.9%   5.2%   99%    67%                             
  before                          -410   10.8k   59%   24%   83%   12%  -6.4%   5.4%   99%    68%       8 [-2.1k..2.4k]  0.512
  new                             6.7k    7.9k   78%    7%   85%   31%  -1.4%   0.8%   95%    38%    7.1k [3.5k..11.4k]  0.000
  new_only_evidence               3.3k    8.3k   66%   17%   84%   13%  -4.7%   1.4%   91%    35%      3.7k [296..7.8k]  0.018
  new_only_patience               4.7k    9.4k   68%   13%   81%   25%  -5.2%   3.2%   99%    70%     5.1k [1.7k..9.0k]  0.000
  new_x00                         3.7k    4.0k   81%    5%   87%   61%  -1.0%   0.4%   95%    11%      4.1k [969..8.0k]  0.003
  new_x15                         6.2k    7.0k   80%    6%   86%   43%  -1.2%   0.7%   95%    27%    6.6k [3.2k..10.8k]  0.000

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  live_before                     9.7k   20.3k   70%   18%   89%   44%  -6.3%   3.9%   99%    67%                             
  before                         11.4k   20.8k   71%   17%   88%   46%  -5.5%   2.2%   99%    68%     1.7k [-407..3.7k]  0.056
  new                            13.4k   14.5k   85%    4%   90%   64%   0.0%   0.9%   94%    37%     3.7k [-419..8.1k]  0.037
  new_only_evidence              10.9k   14.9k   76%   12%   88%   49%  -3.5%   1.1%   91%    34%    1.2k [-2.8k..5.1k]  0.277
  new_only_patience              14.2k   18.4k   78%    8%   87%   57%  -4.0%   4.6%   99%    71%      4.5k [706..8.3k]  0.008
  new_x00                         4.9k    5.1k   87%    4%   91%   79%   0.0%   0.2%   95%    11%  -4.8k [-8.1k..-1.1k]  0.990
  new_x15                        10.1k   10.8k   86%    4%   90%   73%   0.0%   0.7%   94%    26%     400 [-3.4k..4.5k]  0.444

=== profit — 11 segments, 219 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
live_before           -5.5k     1.4k    22.2k    -3.2k     5.5k    36.2k     9.4k    -5.5k
before                -4.5k     2.1k    27.5k    -3.7k     1.0k    37.8k    10.0k    -4.5k
new                     220    12.3k    31.9k     2.0k    17.0k    38.6k    17.0k      220
new_only_evidence       220    12.3k    31.9k     2.0k    17.0k    38.6k    17.0k      220
new_only_patience     -4.5k     2.1k    27.5k    -3.7k     1.0k    37.8k    10.0k    -4.5k
new_x00                2.4k    12.1k    21.9k     4.3k    15.6k    27.2k    13.9k     2.4k
new_x15                 815    15.2k    31.2k     3.6k    19.0k    36.7k    17.8k      815

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  live_before                     1.4k   12.2k   68%   21%   89%   17%  -9.7%  23.9%  100%    94%                             
  before                          2.1k   12.4k   68%   22%   90%   14% -11.3%  10.8%  100%    94%    687 [-6.1k..10.0k]  0.466
  new                            12.3k   18.7k   83%   12%   95%   34%  -5.4%   3.2%  100%    82%   10.9k [-642..26.4k]  0.030
  new_only_evidence              12.3k   18.7k   83%   12%   95%   34%  -5.4%   3.2%  100%    82%   10.9k [-642..26.4k]  0.030
  new_only_patience               2.1k   12.4k   68%   22%   90%   14% -11.3%  10.8%  100%    94%    687 [-6.1k..10.0k]  0.466
  new_x00                        12.1k   14.3k   88%    8%   96%   66%  -3.2%   2.1%   99%    45%   10.6k [-367..26.0k]  0.031
  new_x15                        15.2k   19.4k   86%    9%   96%   49%  -5.0%   1.7%  100%    70%   13.8k [2.4k..29.3k]  0.010

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  live_before                    36.2k   46.5k   78%   15%   93%   48%  -6.2%   5.5%  100%    93%                             
  before                         37.8k   48.1k   81%   15%   95%   50%  -6.6%   4.1%  100%    94%    1.6k [-3.7k..6.4k]  0.289
  new                            38.6k   43.7k   92%    6%   98%   74%  -1.3%   4.7%   99%    79%    2.4k [-4.2k..8.9k]  0.244
  new_only_evidence              38.6k   43.7k   92%    6%   98%   74%  -1.3%   4.7%   99%    79%    2.4k [-4.2k..8.9k]  0.244
  new_only_patience              37.8k   48.1k   81%   15%   95%   50%  -6.6%   4.1%  100%    94%    1.6k [-3.7k..6.4k]  0.289
  new_x00                        27.2k   28.6k   96%    3%   99%   89%   0.4%   1.7%   99%    40% -9.1k [-15.7k..-3.1k]  0.998
  new_x15                        36.7k   40.2k   94%    4%   98%   83%   0.0%   2.9%   99%    66%     434 [-5.7k..6.6k]  0.450
```

### Active

```text
=== active — 11 segments, 1773 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
live_before          -10.9k     7.2k    34.7k    -5.1k    16.7k    49.6k    15.4k   -10.9k
before                -9.7k     8.4k    36.1k    -4.8k    19.2k    53.0k    17.0k    -9.7k
new                    1.5k    17.2k    34.3k     5.2k    25.7k    50.6k    22.4k     1.5k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  live_before                     7.2k   28.3k   72%   16%   88%   29%  -3.9%  15.8%  100%    53%                             
  before                          8.4k   29.7k   72%   16%   89%   30%  -4.1%  10.8%  100%    54%    1.1k [-1.7k..4.7k]  0.283
  new                            17.2k   24.9k   81%    8%   89%   42%  -2.4%  10.9%  100%    56%    9.9k [4.7k..15.8k]  0.000

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  live_before                    49.6k   65.7k   84%    9%   94%   70%  -3.0%  18.7%  100%    48%                             
  before                         53.0k   69.0k   84%    9%   93%   70%  -2.6%  16.4%  100%    49%      3.5k [601..6.5k]  0.005
  new                            50.6k   57.2k   89%    5%   94%   76%   0.0%  15.5%  100%    52%     998 [-3.8k..6.3k]  0.377
```

### Mean of the six assumptions, paired day bootstrap

```text
active     new                  vs live_before    22.4k vs   15.4k  diff    7.1k [3.5k .. 11.3k]  one-sided p 0.0000  (38 days)
active     before               vs live_before    17.0k vs   15.4k  diff    1.7k [152 .. 3.4k]  one-sided p 0.0144  (38 days)
overnight  new                  vs live_before     7.6k vs    1.7k  diff    5.8k [2.5k .. 9.6k]  one-sided p 0.0000  (37 days)
overnight  new_only_evidence    vs live_before     4.7k vs    1.7k  diff    3.0k [-214 .. 6.6k]  one-sided p 0.0362  (37 days)
overnight  new_only_patience    vs live_before     6.4k vs    1.7k  diff    4.6k [1.8k .. 7.7k]  one-sided p 0.0008  (37 days)
overnight  before               vs live_before     2.4k vs    1.7k  diff     618 [-915 .. 2.4k]  one-sided p 0.2348  (37 days)
profit     new                  vs live_before    17.0k vs    9.4k  diff    7.6k [-103 .. 16.9k]  one-sided p 0.0274  (37 days)
profit     new_only_evidence    vs live_before    17.0k vs    9.4k  diff    7.6k [-103 .. 16.9k]  one-sided p 0.0274  (37 days)
profit     new_only_patience    vs live_before    10.0k vs    9.4k  diff     602 [-3.4k .. 4.5k]  one-sided p 0.3696  (37 days)
profit     before               vs live_before    10.0k vs    9.4k  diff     602 [-3.4k .. 4.5k]  one-sided p 0.3696  (37 days)
active     new                  vs before         22.4k vs   17.0k  diff    5.4k [2.1k .. 9.4k]  one-sided p 0.0002  (38 days)
overnight  new                  vs before          7.6k vs    2.4k  diff    5.2k [1.9k .. 8.6k]  one-sided p 0.0014  (37 days)
profit     new                  vs before         17.0k vs   10.0k  diff    7.0k [-163 .. 14.5k]  one-sided p 0.0278  (37 days)
```


## Full tuning period (exploration)

### Max profit

```text
=== profit — 11 segments, 213 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x00                   -3.7k    11.8k    27.0k    -5.3k    12.9k    32.2k    12.5k    -5.3k
x30                   -4.6k     2.2k    27.3k    -4.0k      875    37.9k     9.9k    -4.6k
live_x30              -5.6k     1.4k    21.7k    -3.5k     5.4k    36.3k     9.3k    -5.6k
long72                -1.7k    10.8k    30.3k      511    13.6k    36.2k    14.9k    -1.7k
long168                  56    12.1k    31.9k     1.8k    16.8k    38.5k    16.9k       56
long336                2.2k    11.0k    27.9k     3.9k    14.2k    34.3k    15.6k     2.2k
live_long72           -1.3k     9.4k    30.9k      355    12.4k    36.9k    14.8k    -1.3k
live_long168              5    12.5k    31.7k     2.3k    16.5k    39.5k    17.1k        5
long168_x15             664    15.1k    31.2k     3.4k    18.9k    36.7k    17.7k      664
long168_x00            2.2k    11.9k    22.0k     4.2k    15.4k    27.0k    13.8k     2.2k
pro_sim36             -3.9k     1.8k    21.6k    -3.3k     8.4k    29.1k     8.9k    -3.9k
pro_sim48              -517     5.5k    24.1k      220     9.0k    33.2k    11.9k     -517
long168_sim36          1.4k    12.0k    30.0k     3.3k    17.4k    36.6k    16.8k     1.4k
long72_sim36            504    13.5k    31.8k     1.6k    14.9k    38.8k    16.9k      504

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                            11.8k   17.6k   79%   14%   93%   53%  -7.3%   8.6%  100%    79%   10.3k [1.6k..21.0k]  0.011
  x30                             2.2k   12.7k   68%   22%   90%   14% -11.8%  10.8%  100%    94%    707 [-7.1k..10.6k]  0.445
  live_x30                        1.4k   12.5k   68%   21%   89%   17% -10.0%  23.9%  100%    94%                             
  long72                         10.8k   18.6k   78%   16%   94%   32%  -6.0%   5.2%   99%    87%   9.3k [-1.3k..23.5k]  0.061
  long168                        12.1k   18.7k   83%   12%   95%   34%  -5.4%   3.2%  100%    82%  10.7k [-1.2k..26.2k]  0.045
  long336                        11.0k   16.6k   83%   11%   94%   36%  -4.9%   4.3%   99%    73%   9.6k [-2.0k..25.0k]  0.060
  live_long72                     9.4k   17.4k   79%   15%   94%   33%  -7.1%   5.2%   99%    87%   8.0k [-3.4k..22.4k]  0.108
  live_long168                   12.5k   18.6k   83%   11%   95%   35%  -5.9%   3.9%  100%    81%  11.0k [-1.5k..26.8k]  0.047
  long168_x15                    15.1k   19.4k   86%   10%   96%   50%  -5.1%   1.7%  100%    70%   13.7k [2.2k..29.5k]  0.009
  long168_x00                    11.9k   14.1k   88%    8%   96%   66%  -3.3%   2.1%   99%    45%   10.4k [-431..25.3k]  0.036
  pro_sim36                       1.8k   10.6k   71%   19%   90%   17% -15.1%  14.9%  100%    94%    364 [-9.2k..13.5k]  0.525
  pro_sim48                       5.5k   12.1k   72%   17%   89%   19% -10.1%  11.3%  100%    95%   4.0k [-5.5k..17.2k]  0.262
  long168_sim36                  12.0k   16.7k   83%   12%   95%   39%  -4.7%   8.5%  100%    82%  10.5k [-2.6k..28.9k]  0.090
  long72_sim36                   13.5k   18.6k   81%   12%   93%   38%  -3.2%   5.5%  100%    90%   12.0k [1.8k..26.5k]  0.008

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                            32.2k   36.6k   88%    8%   96%   78%  -3.4%  20.0%  100%    76%  -4.1k [-15.0k..4.7k]  0.775
  x30                            37.9k   48.4k   81%   15%   95%   49%  -6.6%   4.1%  100%    93%    1.6k [-3.6k..6.7k]  0.274
  live_x30                       36.3k   46.9k   78%   15%   93%   48%  -6.5%   5.5%  100%    92%                             
  long72                         36.2k   42.9k   89%    8%   97%   71%  -3.0%   3.9%  100%    88%    -149 [-7.1k..6.2k]  0.523
  long168                        38.5k   43.7k   92%    6%   98%   75%  -1.5%   4.7%   99%    79%    2.2k [-4.4k..9.2k]  0.273
  long336                        34.3k   38.3k   93%    5%   97%   76%   0.0%   4.3%   98%    71%   -2.0k [-9.4k..4.8k]  0.707
  live_long72                    36.9k   43.5k   88%    8%   97%   72%  -3.0%   4.0%  100%    86%     562 [-6.3k..6.6k]  0.439
  live_long168                   39.5k   44.6k   92%    6%   98%   75%  -1.0%   4.7%   99%    80%   3.2k [-3.6k..10.0k]  0.198
  long168_x15                    36.7k   40.3k   94%    4%   98%   83%   0.0%   2.9%   99%    66%     348 [-6.0k..5.9k]  0.471
  long168_x00                    27.0k   28.5k   96%    3%   99%   90%   0.4%   1.7%   99%    40% -9.3k [-16.1k..-3.5k]  0.998
  pro_sim36                      29.1k   38.0k   82%   13%   95%   53%  -6.9%  25.4%  100%    93%  -7.2k [-18.3k..1.7k]  0.927
  pro_sim48                      33.2k   40.0k   82%   13%   95%   55%  -7.3%  11.7%  100%    93%  -3.1k [-11.1k..5.0k]  0.778
  long168_sim36                  36.6k   40.8k   93%    5%   98%   76%  -0.6%   6.3%   99%    80%     336 [-7.0k..7.9k]  0.481
  long72_sim36                   38.8k   42.7k   91%    6%   97%   74%  -1.3%   7.3%  100%    88%   2.5k [-5.3k..10.2k]  0.292
```

### Away

```text
=== overnight — 11 segments, 73 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x00                    -992     2.3k     4.7k        1     3.7k     6.1k     2.6k     -992
x15                   -3.8k      733     6.7k    -2.7k     3.8k    10.2k     2.5k    -3.8k
x30                   -3.9k     -410     7.0k    -3.0k     3.1k    11.4k     2.4k    -3.9k
live_x30              -4.2k     -418     6.5k    -3.1k     2.0k     9.7k     1.7k    -4.2k
long72                -1.3k     2.3k     7.8k     -299     4.7k    10.7k     4.0k    -1.3k
long168                -211     3.3k     8.4k      588     5.4k    10.9k     4.7k     -211
long336                 255     3.2k     6.5k      807     4.4k     8.3k     3.9k      255
live_long168           -271     3.2k     8.4k      537     5.2k    10.8k     4.6k     -271
long168_x00            1.2k     2.9k     3.8k     1.7k     3.6k     4.4k     2.9k     1.2k
long168_x15             425     3.7k     6.8k     1.2k     5.5k     8.5k     4.4k      425
away_simonly8          -701     2.6k     8.0k      256     4.5k    12.1k     4.5k     -701
away_simonly12         -469     3.0k     7.9k      603     4.4k    12.0k     4.6k     -469
away_simonly16          814     4.7k    10.2k     2.0k     6.4k    14.2k     6.4k      814
long168_sim12          1.4k     5.7k    10.6k     2.4k     8.1k    12.9k     6.9k     1.4k
long168_x00_sim12      1.8k     3.4k     4.1k     2.4k     4.1k     4.7k     3.4k     1.8k
x00_sim12               164     2.2k     4.4k     1.6k     3.7k     5.9k     3.0k      164

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                             2.3k    6.1k   63%   20%   84%   39%  -6.4%   1.8%   99%    30%      2.7k [480..5.2k]  0.011
  x15                              733    9.9k   61%   23%   84%   21%  -6.2%   3.9%   99%    59%    1.2k [-1.1k..4.1k]  0.179
  x30                             -410   10.8k   59%   24%   83%   12%  -6.4%   5.4%   99%    68%       8 [-2.1k..2.4k]  0.512
  live_x30                        -418   11.2k   61%   23%   84%   12%  -5.9%   5.2%   99%    67%                             
  long72                          2.3k    7.9k   66%   19%   85%   14%  -4.9%   4.4%   95%    41%     2.8k [-193..5.6k]  0.034
  long168                         3.3k    8.3k   66%   17%   84%   13%  -4.7%   1.4%   91%    35%      3.7k [296..7.8k]  0.018
  long336                         3.2k    7.3k   63%   15%   78%   14%  -3.8%   1.5%   87%    30%      3.7k [867..7.1k]  0.004
  live_long168                    3.2k    8.2k   67%   17%   84%   13%  -4.4%   1.4%   91%    35%      3.6k [116..7.6k]  0.023
  long168_x00                     2.9k    4.0k   72%   13%   86%   48%  -4.8%   0.2%   91%    10%      3.3k [169..7.2k]  0.019
  long168_x15                     3.7k    7.0k   69%   16%   85%   25%  -4.9%   1.3%   91%    25%      4.2k [707..8.1k]  0.008
  away_simonly8                   2.6k    8.4k   63%   18%   81%   21%  -5.5%   3.7%   99%    70%      3.0k [277..6.6k]  0.014
  away_simonly12                  3.0k    8.6k   67%   15%   82%   23%  -6.2%   5.1%   99%    70%      3.4k [286..7.3k]  0.016
  away_simonly16                  4.7k    9.4k   68%   13%   81%   25%  -5.2%   3.2%   99%    70%     5.1k [1.7k..9.0k]  0.000
  long168_sim12                   5.7k    7.4k   76%    9%   85%   30%  -4.3%   1.2%   95%    38%    6.1k [2.1k..10.5k]  0.000
  long168_x00_sim12               3.4k    3.9k   80%    7%   87%   60%  -1.8%   0.3%   95%    11%      3.9k [720..7.7k]  0.005
  x00_sim12                       2.2k    4.5k   69%   13%   82%   47%  -6.8%   5.0%   99%    32%     2.6k [-122..5.7k]  0.038

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                             6.1k    8.7k   75%   14%   89%   64%  -5.8%   1.5%   99%    30%   -3.6k [-5.8k..-946]  0.995
  x15                            10.2k   16.9k   72%   17%   89%   54%  -5.0%   2.2%   99%    58%     527 [-2.0k..3.6k]  0.371
  x30                            11.4k   20.8k   71%   17%   88%   46%  -5.5%   2.2%   99%    68%     1.7k [-407..3.7k]  0.056
  live_x30                        9.7k   20.3k   70%   18%   89%   44%  -6.3%   3.9%   99%    67%                             
  long72                         10.7k   15.4k   78%   13%   91%   50%  -3.6%   3.9%   95%    41%    1.0k [-2.3k..4.1k]  0.268
  long168                        10.9k   14.9k   76%   12%   88%   49%  -3.5%   1.1%   91%    34%    1.2k [-2.8k..5.1k]  0.277
  long336                         8.3k   12.5k   73%   11%   84%   46%  -3.7%   1.4%   87%    30%   -1.4k [-4.7k..2.2k]  0.798
  live_long168                   10.8k   14.8k   76%   12%   88%   49%  -3.1%   1.1%   91%    35%    1.2k [-2.7k..5.2k]  0.280
  long168_x00                     4.4k    5.2k   80%   10%   90%   70%  -3.7%   0.1%   91%    10%  -5.3k [-8.6k..-1.7k]  0.995
  long168_x15                     8.5k   10.8k   78%   11%   89%   60%  -3.7%   1.2%   91%    24%   -1.2k [-4.9k..2.7k]  0.747
  away_simonly8                  12.1k   17.4k   74%   12%   87%   53%  -5.6%   3.6%   99%    70%     2.4k [-774..6.2k]  0.079
  away_simonly12                 12.0k   17.3k   76%   11%   87%   56%  -6.0%   5.7%   99%    70%    2.3k [-1.4k..6.5k]  0.125
  away_simonly16                 14.2k   18.4k   78%    8%   87%   57%  -4.0%   4.6%   99%    71%      4.5k [706..8.3k]  0.008
  long168_sim12                  12.9k   14.4k   84%    6%   90%   63%  -1.1%   1.1%   94%    37%    3.2k [-1.1k..7.6k]  0.073
  long168_x00_sim12               4.7k    5.1k   85%    5%   91%   78%  -0.5%   0.1%   95%    11%  -5.0k [-8.2k..-1.2k]  0.991
  x00_sim12                       5.9k    7.7k   79%    9%   88%   70%  -6.3%   3.7%   99%    31%   -3.8k [-6.5k..-904]  0.993
```

### Away: week of evidence with longer selling windows

```text
=== overnight — 11 segments, 73 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
live_x30              -4.2k     -418     6.5k    -3.1k     2.0k     9.7k     1.7k    -4.2k
long168_sim8           1.2k     5.2k    10.0k     2.1k     7.2k    12.4k     6.4k     1.2k
long168_sim16          2.1k     6.7k    11.2k     3.2k     9.0k    13.4k     7.6k     2.1k
long168_sim24          1.7k     5.9k    11.2k     2.8k     8.1k    13.4k     7.2k     1.7k
away_simonly24         1.2k     4.8k    10.3k     1.8k     7.3k    14.0k     6.5k     1.2k
long72_sim16            408     5.7k    10.7k     1.8k     7.8k    13.4k     6.6k      408

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  live_x30                        -418   11.2k   61%   23%   84%   12%  -5.9%   5.2%   99%    67%                             
  long168_sim8                    5.2k    7.4k   74%   10%   85%   25%  -3.1%   1.2%   95%    38%                             
  long168_sim16                   6.7k    7.9k   78%    7%   85%   31%  -1.4%   0.8%   95%    38%                             
  long168_sim24                   5.9k    7.0k   79%    7%   86%   31%  -2.5%   1.4%   95%    39%                             
  away_simonly24                  4.8k    7.6k   70%   10%   81%   28%  -4.7%   3.9%   99%    71%                             
  long72_sim16                    5.7k    7.7k   78%    7%   85%   27%  -1.4%   3.4%   98%    46%                             

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  live_x30                        9.7k   20.3k   70%   18%   89%   44%  -6.3%   3.9%   99%    67%                             
  long168_sim8                   12.4k   14.3k   83%    7%   90%   59%  -1.4%   1.1%   94%    37%                             
  long168_sim16                  13.4k   14.5k   85%    4%   90%   64%   0.0%   0.9%   94%    37%                             
  long168_sim24                  13.4k   14.4k   86%    4%   90%   65%   0.0%   0.6%   95%    38%                             
  away_simonly24                 14.0k   16.6k   78%    8%   86%   58%  -3.5%   3.6%   99%    72%                             
  long72_sim16                   13.4k   15.3k   86%    5%   91%   62%   0.0%   3.1%   97%    44%                             
```

### Active

```text
=== active — 11 segments, 1749 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x00                      79     6.6k    10.6k     3.7k     9.5k    15.4k     7.6k       79
x30                   -9.6k     8.3k    36.3k    -4.7k    19.0k    53.0k    17.1k    -9.6k
live_x30             -10.8k     7.4k    34.8k    -4.9k    16.7k    49.4k    15.4k   -10.8k
act_simonly8           1.0k    13.7k    39.0k     2.7k    23.9k    52.8k    22.2k     1.0k
act_simonly12          1.8k    17.2k    34.1k     5.1k    26.0k    50.7k    22.5k     1.8k
act_simonly24          3.1k    18.0k    33.6k     7.3k    23.1k    45.5k    21.8k     3.1k
x50                   -8.3k      317    41.6k    -4.4k    12.6k    54.8k    16.1k    -8.3k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                             6.6k   10.6k   80%   11%   90%   69%  -3.5%   9.3%  100%    11%    -802 [-5.6k..4.9k]  0.639
  x30                             8.3k   29.6k   73%   16%   89%   30%  -4.1%  10.8%  100%    54%     906 [-1.9k..4.6k]  0.334
  live_x30                        7.4k   28.2k   72%   16%   88%   29%  -3.9%  15.8%  100%    53%                             
  act_simonly8                   13.7k   24.6k   79%   10%   89%   38%  -3.0%  11.4%  100%    56%    6.3k [1.2k..12.2k]  0.005
  act_simonly12                  17.2k   24.9k   81%    8%   89%   42%  -2.4%  10.9%  100%    56%    9.8k [4.6k..16.1k]  0.000
  act_simonly24                  18.0k   21.0k   84%    5%   89%   45%  -0.0%  12.4%  100%    58%   10.6k [4.1k..17.8k]  0.000
  x50                              317   28.1k   70%   19%   89%   15%  -4.1%  14.3%  100%    69% -7.0k [-11.4k..-3.1k]  1.000

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                            15.4k   19.1k   88%    6%   94%   84%  -1.9%  10.0%  100%    10%-34.0k [-39.8k..-26.9k]  1.000
  x30                            53.0k   69.0k   84%    9%   93%   70%  -2.7%  16.4%  100%    49%      3.6k [951..6.4k]  0.002
  live_x30                       49.4k   65.6k   84%    9%   93%   69%  -3.0%  18.7%  100%    48%                             
  act_simonly8                   52.8k   61.8k   88%    5%   93%   75%   0.0%  11.7%  100%    50%    3.4k [-3.0k..9.6k]  0.158
  act_simonly12                  50.7k   57.3k   89%    5%   93%   76%   0.0%  15.5%  100%    52%    1.3k [-3.4k..6.3k]  0.315
  act_simonly24                  45.5k   48.7k   90%    3%   94%   79%   0.0%  11.6%  100%    53%  -3.9k [-10.7k..3.8k]  0.869
  x50                            54.8k   78.0k   82%   11%   93%   60%  -3.4%  17.0%  100%    63%     5.4k [147..10.5k]  0.022
```


## 29 days, 20 October – 17 November 2026

### Max profit

```text
=== profit — 8 segments, 159 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x00                   -2.9k     6.2k    24.3k    -3.7k     8.3k    29.2k    10.2k    -3.7k
x30                   -7.8k     -531    29.1k    -9.2k     3.0k    37.9k     8.7k    -9.2k
live_x30              -7.8k     -531    29.1k    -9.2k     3.0k    37.9k     8.7k    -9.2k
live_x00              -2.9k     6.2k    24.3k    -3.7k     8.3k    29.2k    10.2k    -3.7k
long72                 -950    14.1k    32.1k       43    19.7k    45.9k    18.5k     -950
long168               -2.0k    12.0k    32.8k      427    17.8k    40.5k    16.9k    -2.0k
long336                1.5k    11.6k    27.6k     4.5k    16.2k    35.5k    16.1k     1.5k
long168_x00            2.3k    12.6k    21.0k     3.9k    16.6k    25.3k    13.6k     2.3k
long168_x15            -627    13.3k    32.4k     2.2k    19.6k    37.3k    17.4k     -627
tw100                 -7.7k     5.9k    29.2k    -5.7k    11.7k    39.5k    12.2k    -7.7k
long168_tw100          -586    12.0k    31.4k     1.5k    18.8k    37.5k    16.8k     -586
long168_b6e24           894    10.8k    30.5k     1.7k    15.8k    38.0k    16.3k      894
long168_deep90         -597    12.5k    28.9k     2.0k    16.2k    37.9k    16.2k     -597
pro_b4e8              -4.3k     5.8k    32.6k    -1.1k    10.7k    43.6k    14.6k    -4.3k
hist72                -7.8k     -531    29.1k    -9.2k     3.0k    37.9k     8.7k    -9.2k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                             6.2k   13.4k   78%   17%   95%   52%  -8.9%  21.1%  100%    82%   6.7k [-2.9k..16.0k]  0.069
  x30                             -531   11.2k   71%   21%   92%   12% -15.1%  12.0%  100%    93%                             
  live_x30                        -531   11.2k   71%   21%   92%   12% -15.1%  12.0%  100%    93%              0 [0..0]  1.000
  live_x00                        6.2k   13.4k   78%   17%   95%   52%  -8.9%  21.1%  100%    82%   6.7k [-2.9k..16.0k]  0.069
  long72                         14.1k   20.8k   83%   13%   96%   38%  -4.8%   6.4%  100%    86%   14.7k [6.6k..22.5k]  0.000
  long168                        12.0k   18.7k   86%   11%   98%   33%  -4.8%   4.7%   99%    80%   12.5k [2.4k..23.2k]  0.007
  long336                        11.6k   16.5k   85%   10%   95%   31%  -2.6%   4.3%   99%    72%   12.1k [3.3k..20.1k]  0.002
  long168_x00                    12.6k   14.8k   90%    8%   97%   65%  -2.3%   2.7%  100%    43%   13.1k [4.9k..22.0k]  0.001
  long168_x15                    13.3k   18.0k   87%   10%   98%   45%  -4.5%   4.7%   99%    67%   13.8k [5.0k..22.9k]  0.001
  tw100                           5.9k   15.6k   77%   18%   95%   45%  -9.0%  11.2%  100%    93%     6.4k [-74..12.7k]  0.027
  long168_tw100                  12.0k   17.0k   88%   11%   99%   47%  -4.7%   4.6%   99%    69%   12.6k [4.7k..20.3k]  0.001
  long168_b6e24                  10.8k   15.6k   84%    9%   93%   22%  -2.3%   5.4%   99%    75%   11.3k [2.5k..19.8k]  0.005
  long168_deep90                 12.5k   19.7k   83%   14%   97%   31%  -4.8%   4.9%  100%    86%   13.0k [3.7k..22.3k]  0.001
  pro_b4e8                        5.8k   22.5k   73%   18%   91%   12%  -4.5%  10.7%   99%    88%   6.4k [-2.4k..14.9k]  0.073
  hist72                          -531   11.2k   71%   21%   92%   12% -15.1%  12.0%  100%    93%              0 [0..0]  1.000

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                            29.2k   34.6k   88%    9%   97%   78%  -5.2%  21.6%  100%    80%  -8.7k [-23.6k..4.4k]  0.896
  x30                            37.9k   50.4k   83%   13%   96%   45%  -6.4%   6.3%  100%    92%                             
  live_x30                       37.9k   50.4k   83%   13%   96%   45%  -6.4%   6.3%  100%    92%              0 [0..0]  1.000
  live_x00                       29.2k   34.6k   88%    9%   97%   78%  -5.2%  21.6%  100%    80%  -8.7k [-23.6k..4.4k]  0.896
  long72                         45.9k   50.7k   94%    5%   99%   71%  -0.0%   3.2%   99%    85%   8.0k [-3.9k..18.7k]  0.086
  long168                        40.5k   45.8k   93%    5%   99%   72%  -0.1%   3.0%   99%    79%   2.6k [-8.1k..12.1k]  0.280
  long336                        35.5k   39.3k   92%    4%   97%   72%   0.0%   4.3%   98%    72% -2.4k [-16.2k..10.1k]  0.651
  long168_x00                    25.3k   27.2k   95%    3%   98%   87%   0.3%   2.0%   99%    39%-12.6k [-22.8k..-3.5k]  0.996
  long168_x15                    37.3k   40.9k   95%    4%   98%   83%   0.0%   3.5%  100%    65%   -561 [-11.8k..9.0k]  0.521
  tw100                          39.5k   47.5k   89%    8%   97%   71%  -5.0%   9.0%  100%    93%  1.6k [-10.4k..13.0k]  0.389
  long168_tw100                  37.5k   41.4k   95%    4%   99%   80%   0.1%   3.6%  100%    68%   -407 [-10.4k..9.9k]  0.537
  long168_b6e24                  38.0k   42.0k   93%    4%   97%   63%   0.0%   3.3%   99%    71%    91 [-10.4k..10.5k]  0.483
  long168_deep90                 37.9k   43.1k   93%    6%   99%   65%  -0.3%   3.7%  100%    85%     4 [-12.6k..11.3k]  0.509
  pro_b4e8                       43.6k   59.4k   85%   10%   95%   48%  -3.2%   6.2%   99%    85%   5.7k [-4.4k..15.6k]  0.133
  hist72                         37.9k   50.4k   83%   13%   96%   45%  -6.4%   6.3%  100%    92%              0 [0..0]  1.000
```

### Away

```text
=== overnight — 8 segments, 54 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x00                   -1.3k     1.4k     3.1k     -777     2.4k     4.1k     1.5k    -1.3k
x15                   -8.4k    -3.6k     1.4k    -7.4k    -1.3k     3.9k    -2.6k    -8.4k
x30                   -7.1k    -3.1k     3.5k    -6.6k    -1.4k     5.5k    -1.5k    -7.1k
long72                -3.1k       71     4.8k    -2.5k     1.5k     6.6k     1.2k    -3.1k
long168                -144     3.4k     8.4k      691     4.9k    10.2k     4.6k     -144
away_simonly12        -3.1k     1.3k     8.6k    -2.1k     3.0k    11.0k     3.1k    -3.1k
tw100                 -6.6k    -3.3k     3.7k    -6.2k    -1.5k     6.3k    -1.3k    -6.6k
away_nodip            -8.8k    -3.9k     3.1k    -7.9k    -2.3k     4.6k    -2.5k    -8.8k
away_1win            -12.3k    -8.2k     -146   -11.4k    -5.8k     2.9k    -5.8k   -12.3k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                             1.4k    6.2k   65%   21%   87%   41%  -8.9%   2.6%   98%    32%   4.5k [-1.6k..11.9k]  0.085
  x15                            -3.6k    7.8k   62%   24%   86%   26%  -8.4%  12.4%   98%    62%    -470 [-4.4k..3.8k]  0.570
  x30                            -3.1k    9.1k   63%   22%   85%   17%  -8.1%  11.8%   98%    71%                             
  long72                            71    7.6k   60%   22%   82%   13%  -6.5%   7.9%   91%    42%   3.2k [-2.5k..11.2k]  0.176
  long168                         3.4k    8.5k   67%   17%   85%   16%  -4.9%   2.5%   87%    36%    6.5k [-673..15.6k]  0.052
  away_simonly12                  1.3k    7.7k   69%   14%   85%   25%  -5.8%   9.2%   99%    73%    4.4k [-932..11.0k]  0.055
  tw100                          -3.3k    8.7k   63%   21%   85%   19%  -8.1%  11.7%   98%    71%    -137 [-1.9k..1.4k]  0.553
  away_nodip                     -3.9k    9.7k   67%   27%   95%   20%  -8.5%  12.2%   98%    72%    -781 [-3.3k..1.6k]  0.740
  away_1win                      -8.2k    6.8k   58%   27%   85%   15%  -8.9%  16.2%   98%    81%  -5.1k [-7.6k..-2.7k]  1.000

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                             4.1k    8.4k   71%   18%   90%   61%  -8.8%   2.1%   98%    31%   -1.5k [-7.8k..6.3k]  0.656
  x15                             3.9k   14.1k   71%   19%   90%   55%  -8.9%   7.7%   98%    62%   -1.7k [-5.5k..2.5k]  0.777
  x30                             5.5k   17.7k   70%   18%   88%   49%  -8.3%  10.7%   98%    70%                             
  long72                          6.6k   14.0k   71%   17%   88%   44%  -6.5%   7.2%   91%    42%    1.1k [-5.2k..9.9k]  0.405
  long168                        10.2k   14.5k   76%   12%   88%   49%  -5.1%   0.7%   87%    35%   4.7k [-2.9k..14.2k]  0.142
  away_simonly12                 11.0k   17.2k   77%   10%   88%   59%  -7.2%   5.6%   99%    73%    5.5k [-489..13.4k]  0.042
  tw100                           6.3k   17.8k   71%   18%   89%   50%  -8.3%  10.7%   98%    71%      732 [-985..2.4k]  0.182
  away_nodip                      4.6k   18.1k   74%   23%   98%   53%  -8.9%  11.2%   98%    71%    -946 [-4.6k..2.6k]  0.721
  away_1win                       2.9k   17.0k   68%   21%   89%   44%  -8.9%  10.5%   98%    80%   -2.6k [-5.4k..-127]  0.980
```

### Traded-bucket series against the regular grid; 50% order size

```text
=== overnight — 8 segments, 54 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x30                   -7.1k    -3.1k     3.5k    -6.6k    -1.4k     5.5k    -1.5k    -7.1k
live_x30              -8.2k    -4.1k     3.0k    -7.4k    -2.4k     5.5k    -2.3k    -8.2k
x50                   -6.6k    -3.6k     4.7k    -5.7k    -1.1k     7.8k     -763    -6.6k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                            -3.1k    9.1k   63%   22%   85%   17%  -8.1%  11.8%   98%    71%                             
  live_x30                       -4.1k    8.4k   64%   22%   86%   18%  -8.2%  15.0%   98%    71%    -997 [-3.7k..1.2k]  0.782
  x50                            -3.6k    9.5k   61%   23%   85%   14%  -7.8%  12.2%   98%    72%    -439 [-3.4k..2.4k]  0.626

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                             5.5k   17.7k   70%   18%   88%   49%  -8.3%  10.7%   98%    70%                             
  live_x30                        5.5k   17.5k   72%   17%   90%   48%  -8.9%  11.3%   98%    71%     -60 [-3.0k..2.7k]  0.504
  x50                             7.8k   21.2k   69%   19%   88%   41%  -8.2%  10.6%   98%    71%    2.2k [-1.4k..5.8k]  0.128

=== profit — 8 segments, 159 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x30                   -7.8k     -531    29.1k    -9.2k     3.0k    37.9k     8.7k    -9.2k
live_x30              -5.9k     1.7k    32.6k    -6.0k     2.9k    43.3k    11.4k    -6.0k
x50                   -7.9k      291    21.3k    -5.7k     1.8k    29.3k     6.5k    -7.9k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                             -531   11.2k   71%   21%   92%   12% -15.1%  12.0%  100%    93%                             
  live_x30                        1.7k   14.1k   70%   22%   92%   13% -16.5%  14.6%  100%    93%    2.2k [-3.7k..8.8k]  0.276
  x50                              291   13.2k   71%   25%   95%   12% -12.2%  12.6%  100%    95%     822 [-4.1k..6.6k]  0.370

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                            37.9k   50.4k   83%   13%   96%   45%  -6.4%   6.3%  100%    92%                             
  live_x30                       43.3k   55.6k   82%   12%   95%   47%  -6.6%   5.4%  100%    93%    5.4k [-313..10.9k]  0.030
  x50                            29.3k   46.3k   78%   17%   96%   36% -10.1%  10.1%  100%    95% -8.6k [-16.8k..-1.5k]  0.994
```

### Active

```text
=== active — 8 segments, 1293 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x30                  -12.8k     8.7k    38.0k    -4.7k    19.8k    54.9k    17.3k   -12.8k
live_x30             -13.1k     9.0k    36.9k    -5.2k    18.0k    52.0k    16.3k   -13.1k
act_simonly12           846    13.8k    41.3k     2.9k    25.9k    52.9k    22.9k      846
x50                   -9.6k     2.2k    45.1k    -2.1k    13.2k    64.7k    18.9k    -9.6k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                             8.7k   31.7k   72%   16%   89%   28%  -4.6%  24.2%   99%    57%                             
  live_x30                        9.0k   31.4k   71%   17%   88%   28%  -4.8%  18.3%  100%    55%     243 [-3.9k..5.4k]  0.508
  act_simonly12                  13.8k   22.8k   81%    9%   90%   40%  -3.2%  12.2%  100%    60%   5.0k [-5.5k..15.3k]  0.180
  x50                             2.2k   31.9k   70%   18%   88%   13%  -4.5%  21.2%   99%    71% -6.5k [-11.8k..-1.5k]  0.997

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                            54.9k   72.8k   84%    9%   93%   69%  -3.2%  13.4%   99%    51%                             
  live_x30                       52.0k   70.5k   83%    9%   93%   69%  -3.5%  15.6%  100%    51%   -2.9k [-5.5k..-429]  0.989
  act_simonly12                  52.9k   61.4k   88%    5%   93%   76%  -0.1%  11.5%  100%    55%  -2.0k [-13.5k..8.0k]  0.661
  x50                            64.7k   89.2k   82%   11%   93%   59%  -3.4%  13.9%  100%    64%   9.8k [-3.7k..21.8k]  0.072
```


## 12 days, 6 – 17 November 2026 (first trial)

### Max profit

```text
=== profit — 3 segments, 57 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x00                  -10.0k     1.0k    21.6k    -7.0k     3.6k    27.3k     6.1k   -10.0k
x15                   -8.4k      323    19.6k    -6.1k      889    27.0k     5.5k    -8.4k
x30                  -10.9k   -12.9k    13.5k   -13.3k   -11.1k    19.6k    -2.5k   -13.3k
pro_b6e24             -2.0k     1.6k    11.5k    -5.7k      283    21.9k     4.6k    -5.7k
pro_b18e24            -2.1k      854    -1.8k     -130    -7.5k     9.4k     -209    -7.5k
pro_b2e4               1.2k     6.8k    26.5k     3.6k    13.9k    37.5k    14.9k     1.2k
pro_b4e8               1.2k    13.6k    31.4k     4.6k    19.2k    39.1k    18.2k     1.2k
pro_b6e12             -1.6k     3.0k    30.6k      994     8.3k    36.4k    13.0k    -1.6k
tw50                  -2.7k     6.2k    20.3k       -2     8.7k    25.0k     9.6k    -2.7k
tw100                  -199    14.4k    31.3k    -2.7k    15.1k    37.5k    15.9k    -2.7k
deep90                -5.7k    -8.1k     8.5k   -12.4k    -4.8k    21.5k     -172   -12.4k
deep180               -4.0k    -6.0k    12.4k   -12.0k    -4.8k    20.3k     1.0k   -12.0k
hist48                -5.9k     5.2k    22.7k    -2.1k     5.7k    31.7k     9.5k    -5.9k
hist72                 3.3k    12.6k    35.9k     5.1k    15.9k    42.2k    19.2k     3.3k
rp4                  -10.0k    -9.8k    14.0k   -13.1k    -9.1k    22.2k     -961   -13.1k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                             1.0k    7.0k   77%   16%   93%   51% -11.4%   5.6%   98%    81%   14.0k [2.5k..24.2k]  0.006
  x15                              323    7.8k   77%   19%   96%   31%  -7.1%   8.4%   98%    90%   13.3k [8.0k..19.0k]  0.000
  x30                           -12.9k    1.6k   62%   34%   96%   15%  -7.8%  12.1%   98%    93%                             
  pro_b6e24                       1.6k   12.7k   71%   24%   95%   10%  -8.5%   7.5%   98%    92%    14.5k [337..30.8k]  0.021
  pro_b18e24                       854    9.2k   67%   25%   92%   18% -11.4%   8.7%   98%    92%  13.8k [-2.3k..32.8k]  0.065
  pro_b2e4                        6.8k   20.5k   65%   15%   81%    5%  -2.0%   2.8%   98%    70%   19.8k [1.5k..37.6k]  0.021
  pro_b4e8                       13.6k   27.3k   74%   17%   90%   13%  -2.8%   3.1%   98%    87%   26.5k [4.9k..48.1k]  0.010
  pro_b6e12                       3.0k   18.4k   73%   20%   93%   15%  -4.5%   9.7%   98%    91%   16.0k [3.9k..32.1k]  0.006
  tw50                            6.2k   16.7k   74%   22%   96%   31%  -8.2%   6.8%   98%    93%   19.1k [8.1k..33.4k]  0.000
  tw100                          14.4k   20.7k   83%   13%   96%   49%  -7.1%   2.1%   98%    90%  27.3k [12.3k..43.9k]  0.000
  deep90                         -8.1k    4.0k   70%   24%   94%   10%  -9.7%  11.4%   98%    93%    4.8k [-612..10.3k]  0.043
  deep180                        -6.0k    6.3k   68%   26%   93%   12% -11.0%  10.7%   98%    93%    7.0k [2.4k..12.6k]  0.000
  hist48                          5.2k   15.2k   75%   20%   95%   22%  -8.5%   6.1%   98%    91%   18.2k [1.6k..38.2k]  0.012
  hist72                         12.6k   20.0k   79%   16%   95%   23%  -4.7%   0.9%   98%    90%   25.5k [3.8k..48.4k]  0.001
  rp4                            -9.8k    3.2k   69%   27%   96%   15%  -7.7%  12.0%   98%    93%     3.1k [1.3k..5.4k]  0.000

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                            27.3k   30.7k   92%    6%   98%   80%  -0.9%   5.5%   98%    79%   7.7k [-3.0k..18.4k]  0.080
  x15                            27.0k   33.0k   82%   14%   96%   64%  -9.9%   7.0%   98%    91%   7.4k [-1.6k..16.1k]  0.058
  x30                            19.6k   30.1k   77%   22%   98%   45%  -8.4%   7.7%   98%    93%                             
  pro_b6e24                      21.9k   32.1k   79%   17%   96%   47%  -7.0%   7.4%   98%    93%   2.3k [-7.7k..12.1k]  0.316
  pro_b18e24                      9.4k   19.6k   72%   23%   95%   36% -15.9%   8.5%   98%    91%-10.2k [-18.4k..-2.4k]  0.995
  pro_b2e4                       37.5k   51.8k   79%   11%   90%   30%  -1.9%   2.4%   98%    66%    17.8k [995..32.0k]  0.019
  pro_b4e8                       39.1k   59.8k   86%   10%   95%   50%  -2.1%   7.9%   98%    85%  19.5k [-8.1k..42.1k]  0.078
  pro_b6e12                      36.4k   48.4k   86%   12%   98%   53%  -4.4%   7.7%   98%    88%   16.8k [3.4k..30.0k]  0.007
  tw50                           25.0k   36.3k   82%   16%   98%   55%  -9.8%   5.8%   98%    93%   5.4k [-5.4k..16.1k]  0.187
  tw100                          37.5k   44.2k   89%    9%   98%   76%  -3.9%   5.6%   98%    89%   17.9k [2.1k..32.3k]  0.013
  deep90                         21.5k   33.1k   77%   19%   96%   39%  -6.4%   8.9%   98%    93%    1.9k [-2.7k..6.3k]  0.203
  deep180                        20.3k   33.2k   73%   22%   96%   33%  -9.4%   9.3%   98%    92%     680 [-5.5k..7.3k]  0.420
  hist48                         31.7k   41.5k   82%   16%   98%   55%  -6.8%   2.9%   98%    93%  12.0k [-5.2k..29.5k]  0.096
  hist72                         42.2k   49.0k   87%   11%   97%   64%  -2.9%   0.6%   98%    89%   22.6k [-663..45.1k]  0.029
  rp4                            22.2k   33.2k   79%   19%   98%   44%  -9.7%   7.5%   98%    92%    2.6k [-1.3k..7.3k]  0.136
```

### Max profit: evidence over days

```text
=== profit — 3 segments, 57 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x30                  -10.9k   -12.9k    13.5k   -13.3k   -11.1k    19.6k    -2.5k   -13.3k
long72                 2.8k    12.2k    34.7k     4.8k    18.8k    44.4k    19.6k     2.8k
long168                3.9k    13.0k    31.5k     5.3k    15.9k    32.9k    17.1k     3.9k
long336                5.3k    12.2k    29.6k     6.1k    16.3k    34.4k    17.3k     5.3k
long168_x00            4.4k    13.1k    22.6k     5.8k    16.5k    26.4k    14.8k     4.4k
tw100_x00             -7.7k     5.6k    23.5k    -4.8k     6.9k    26.9k     8.4k    -7.7k
hist72_x00             5.7k    16.7k    29.7k     7.1k    20.7k    35.7k    19.3k     5.7k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                           -12.9k    1.6k   62%   34%   96%   15%  -7.8%  12.1%   98%    93%                             
  long72                         12.2k   18.7k   81%   14%   95%   31%  -3.2%   1.6%   98%    89%   25.1k [3.3k..48.7k]  0.005
  long168                        13.0k   18.1k   84%   10%   94%   35%  -2.2%   0.9%   98%    79%   25.9k [9.3k..44.3k]  0.000
  long336                        12.2k   16.9k   87%    8%   95%   34%  -1.7%   0.4%   98%    72%   25.1k [6.2k..45.0k]  0.000
  long168_x00                    13.1k   15.4k   91%    5%   97%   70%  -0.5%   1.0%   98%    46%   26.0k [8.5k..44.7k]  0.000
  tw100_x00                       5.6k   10.0k   83%   10%   93%   63%  -4.9%   9.7%   98%    68%   18.6k [7.3k..31.4k]  0.000
  hist72_x00                     16.7k   19.4k   88%    8%   96%   63%  -1.9%   0.8%   98%    63%  29.6k [11.5k..48.8k]  0.000

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                            19.6k   30.1k   77%   22%   98%   45%  -8.4%   7.7%   98%    93%                             
  long72                         44.4k   48.9k   92%    6%   98%   73%  -1.7%   0.4%   98%    84%   24.8k [8.3k..40.1k]  0.000
  long168                        32.9k   38.2k   91%    6%   98%   69%  -0.8%   2.8%   98%    77%  13.3k [-4.6k..28.7k]  0.066
  long336                        34.4k   37.6k   93%    3%   96%   70%   0.0%   0.0%   98%    67%    14.8k [632..29.6k]  0.020
  long168_x00                    26.4k   28.5k   97%    3%  100%   90%   0.8%   1.3%   98%    40%   6.8k [-8.2k..20.7k]  0.183
  tw100_x00                      26.9k   29.8k   92%    6%   98%   82%  -0.7%   6.1%   98%    69%   7.3k [-3.9k..17.9k]  0.098
  hist72_x00                     35.7k   39.1k   94%    5%   98%   88%   0.0%   0.9%   98%    63%  16.1k [-2.8k..33.6k]  0.050
```

### Max profit: on top of a week of evidence

```text
=== profit — 3 segments, 54 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x30                  -11.2k   -13.5k    13.0k   -13.9k   -11.0k    19.6k    -2.8k   -13.9k
long168                3.7k    12.7k    31.9k     5.3k    15.8k    33.6k    17.2k     3.7k
long168_x15            5.3k    13.1k    31.3k     4.6k    16.3k    34.7k    17.5k     4.6k
long168_tw100          5.6k    13.9k    30.1k     7.1k    16.1k    32.4k    17.5k     5.6k
long168_tw50           5.0k    12.8k    31.7k     6.0k    16.1k    34.7k    17.7k     5.0k
long168_b6e24          4.5k    12.3k    30.3k     4.8k    15.1k    35.1k    17.0k     4.5k
long168_b6e12          1.6k     8.1k    24.4k     2.5k    11.8k    29.3k    13.0k     1.6k
long168_b4e8           2.7k     9.3k    21.3k     3.9k    12.8k    26.2k    12.7k     2.7k
long168_b12e36            0        0        0        0        0        0        0        0
long168_deep90         3.1k    14.8k    35.0k     4.8k    16.7k    39.7k    19.0k     3.1k
long168_rp4            3.5k    13.4k    29.6k     5.2k    16.3k    34.4k    17.1k     3.5k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                           -13.5k     579   64%   32%   96%   16%  -8.1%  11.9%   98%    92%                             
  long168                        12.7k   18.1k   84%   10%   95%   34%  -2.4%   0.9%   98%    79%   26.2k [7.9k..45.6k]  0.000
  long168_x15                    13.1k   18.3k   89%   10%   98%   48%  -2.2%   2.1%   98%    71%   26.5k [6.6k..47.6k]  0.001
  long168_tw100                  13.9k   18.2k   87%    9%   97%   50%  -1.9%   1.3%   98%    71%   27.4k [7.6k..45.6k]  0.002
  long168_tw50                   12.8k   17.7k   86%   10%   96%   41%  -2.2%   1.0%   98%    76%   26.3k [9.1k..44.8k]  0.000
  long168_b6e24                  12.3k   14.8k   86%    6%   92%   20%  -0.5%   3.3%   98%    71%   25.8k [4.0k..47.6k]  0.010
  long168_b6e12                   8.1k   16.1k   80%   12%   93%   18%  -2.6%   1.4%   97%    59%    21.6k [657..44.0k]  0.022
  long168_b4e8                    9.3k   14.3k   78%    9%   88%   12%  -1.2%   0.8%   88%    41%   22.8k [2.9k..43.4k]  0.013
  long168_b12e36                     0       0    0%    0%    0%    0%   0.0%   0.0%    0%     0%  13.5k [-7.3k..33.9k]  0.103
  long168_deep90                 14.8k   19.2k   90%    8%   97%   30%  -1.7%   0.4%   98%    80%   28.3k [9.0k..48.7k]  0.000
  long168_rp4                    13.4k   18.3k   87%   10%   97%   36%  -2.3%   0.9%   98%    79%   26.8k [8.1k..46.5k]  0.000

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                            19.6k   30.0k   77%   22%   98%   45%  -8.9%   7.7%   98%    93%                             
  long168                        33.6k   39.1k   91%    7%   98%   69%  -1.1%   2.8%   98%    77%  14.0k [-5.0k..30.3k]  0.066
  long168_x15                    34.7k   38.1k   95%    5%   99%   84%   0.3%   2.4%   98%    68%  15.2k [-2.0k..30.7k]  0.044
  long168_tw100                  32.4k   36.8k   95%    4%   98%   81%   0.0%   2.0%   98%    73%  12.9k [-3.7k..27.7k]  0.062
  long168_tw50                   34.7k   39.7k   92%    6%   98%   75%  -0.1%   2.9%   98%    78%  15.2k [-2.5k..30.6k]  0.047
  long168_b6e24                  35.1k   38.4k   93%    4%   97%   61%   0.0%   2.9%   97%    70%  15.6k [-3.0k..33.3k]  0.053
  long168_b6e12                  29.3k   37.0k   86%    7%   93%   59%  -1.6%   1.2%   97%    59%   9.7k [-7.9k..26.8k]  0.156
  long168_b4e8                   26.2k   32.2k   85%    6%   91%   42%  -1.1%   0.4%   85%    38%   6.7k [-9.6k..23.6k]  0.234
  long168_b12e36                     0       0    0%    0%    0%    0%   0.0%   0.0%    0%     0%-19.6k [-37.9k..-3.3k]  0.993
  long168_deep90                 39.7k   43.8k   92%    5%   97%   67%   0.0%   0.6%   98%    79%   20.2k [6.2k..34.7k]  0.001
  long168_rp4                    34.4k   40.0k   91%    6%   98%   70%  -1.0%   3.0%   98%    78%  14.8k [-3.8k..31.1k]  0.054
```

### Away

```text
=== overnight — 3 segments, 19 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x00                    2.0k     4.4k     6.1k     2.8k     6.0k     7.5k     4.8k     2.0k
x15                    1.4k     7.0k    10.9k     2.5k     9.3k    14.2k     7.5k     1.4k
x30                     966     7.1k    13.9k     1.9k     9.4k    17.6k     8.5k      966
away_liq8             -9.9k    -8.1k    -1.6k    -8.8k    -6.8k     1.5k    -5.6k    -9.9k
away_liq12           -12.4k   -13.1k    -5.1k   -11.0k   -12.0k     -284    -9.0k   -13.1k
away_liq16           -10.9k    -3.8k     3.1k    -2.9k    -1.6k      639    -2.6k   -10.9k
away_simonly12         1.7k     7.7k    13.3k     2.9k    10.4k    17.1k     8.9k     1.7k
tw50                    879     6.2k    14.7k     1.9k     9.0k    18.6k     8.5k      879
tw100                   881     6.9k    15.1k     1.9k     9.1k    18.7k     8.8k      881
deep90                  718     5.8k    14.7k     1.6k     8.5k    18.4k     8.3k      718
hist72                 -574     4.1k     8.9k      730     6.6k    12.4k     5.4k     -574
rp4                    1.0k     6.5k    13.7k     2.1k     8.6k    17.6k     8.3k     1.0k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                             4.4k    5.8k   62%   12%   75%   37%  -3.6%   0.3%   95%    26%      -2.7k [-5.4k..1]  0.974
  x15                             7.0k   10.7k   60%   15%   74%   24%  -4.0%   1.1%   95%    55%    -148 [-1.3k..1.1k]  0.600
  x30                             7.1k   11.9k   60%   15%   74%   13%  -3.8%   1.2%   95%    65%                             
  away_liq8                      -8.1k     -90   61%   19%   80%   16%  -8.4%  11.6%   95%    71%-15.2k [-32.0k..-2.1k]  0.995
  away_liq12                    -13.1k   -4.6k   61%   21%   82%   14% -12.3%  13.8%   95%    71%-20.2k [-39.6k..-5.6k]  1.000
  away_liq16                     -3.8k    3.1k   65%   19%   86%   18% -11.5%   8.1%   95%    72% -11.0k [-26.4k..-114]  0.977
  away_simonly12                  7.7k   10.7k   65%    8%   73%   25%  -2.3%   1.3%   95%    66%     617 [-2.8k..3.8k]  0.353
  tw50                            6.2k   11.8k   59%   17%   76%   13%  -4.0%   1.9%   95%    65%     -888 [-2.1k..-60]  1.000
  tw100                           6.9k   11.9k   59%   15%   74%   13%  -4.0%   1.9%   95%    66%    -207 [-1.7k..1.1k]  0.606
  deep90                          5.8k   11.6k   60%   18%   78%   12%  -4.6%   2.7%   95%    65%   -1.3k [-4.5k..1.0k]  0.821
  hist72                          4.1k    8.9k   61%   15%   76%   17%  -4.3%   2.0%   95%    54%   -3.0k [-8.5k..2.2k]  0.860
  rp4                             6.5k   12.4k   61%   17%   79%   12%  -3.8%   1.7%   95%    65%    -631 [-3.0k..1.5k]  0.686

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                             7.5k    8.2k   75%    6%   81%   64%  -3.2%   0.0%   95%    26%-10.2k [-14.4k..-5.7k]  1.000
  x15                            14.2k   16.6k   72%    9%   81%   56%  -2.7%   0.0%   95%    54%    -3.5k [-6.8k..422]  0.964
  x30                            17.6k   20.3k   72%   10%   81%   50%  -3.6%   0.0%   95%    64%                             
  away_liq8                       1.5k    9.4k   72%   15%   87%   50% -11.4%   9.5%   95%    71%-16.1k [-33.0k..-2.9k]  1.000
  away_liq12                      -284    7.8k   75%   13%   88%   53% -11.2%  10.8%   95%    70%-17.9k [-37.5k..-2.7k]  0.995
  away_liq16                       639    8.8k   72%   17%   90%   48% -16.7%  10.9%   95%    72%-17.0k [-32.5k..-3.4k]  0.997
  away_simonly12                 17.1k   18.9k   75%    4%   79%   59%   0.0%   0.5%   95%    64%    -510 [-4.2k..3.3k]  0.593
  tw50                           18.6k   21.0k   72%    9%   81%   51%  -3.1%   0.0%   95%    66%      965 [-297..3.3k]  0.361
  tw100                          18.7k   21.0k   72%    9%   81%   52%  -3.1%   0.0%   95%    66%     1.1k [-248..3.4k]  0.191
  deep90                         18.4k   21.8k   73%   11%   84%   49%  -3.1%   0.1%   95%    66%     769 [-1.9k..3.9k]  0.301
  hist72                         12.4k   16.3k   72%   10%   82%   47%  -3.1%   1.9%   95%    53%  -5.2k [-12.8k..2.5k]  0.892
  rp4                            17.6k   20.9k   70%   10%   81%   53%  -3.1%   0.2%   95%    66%      -6 [-3.3k..2.8k]  0.464
```

### Away: evidence over days

```text
=== overnight — 3 segments, 20 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x30                     949     6.9k    13.6k     1.9k     9.2k    17.3k     8.3k      949
long72                  974     4.7k     9.1k     1.6k     6.1k    11.3k     5.6k      974
long168                1.7k     6.0k    10.7k     2.6k     7.7k    12.3k     6.8k     1.7k
long336                1.8k     5.4k     8.4k     2.6k     6.8k    10.1k     5.9k     1.8k
long168_x00            1.9k     2.9k     3.3k     2.2k     3.4k     3.7k     2.9k     1.9k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                             6.9k   11.7k   59%   14%   73%   13%  -3.8%   1.2%   95%    65%                             
  long72                          4.7k    8.6k   63%   15%   78%   17%  -4.2%   1.0%   94%    43%   -2.3k [-5.8k..1.4k]  0.882
  long168                         6.0k    8.9k   66%   13%   79%   24%  -3.1%   0.1%   90%    36%    -917 [-3.8k..1.8k]  0.728
  long336                         5.4k    7.0k   62%   10%   73%   21%  -1.8%   0.3%   80%    28%   -1.5k [-4.9k..2.7k]  0.788
  long168_x00                     2.9k    3.5k   71%    9%   80%   55%  -2.8%   0.0%   89%    10%   -4.0k [-7.9k..-157]  0.982

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                            17.3k   20.0k   71%   10%   81%   49%  -3.4%   0.0%   95%    65%                             
  long72                         11.3k   15.2k   73%   11%   85%   44%  -3.8%   1.0%   94%    43%  -6.0k [-11.5k..-384]  0.982
  long168                        12.3k   14.2k   75%    8%   83%   57%  -2.6%   0.0%   90%    35%   -5.0k [-10.5k..-89]  0.976
  long336                        10.1k   10.9k   73%    5%   78%   51%   0.0%   0.3%   80%    28% -7.2k [-12.0k..-2.0k]  0.997
  long168_x00                     3.7k    4.2k   77%    8%   85%   73%  -2.9%   0.0%   89%    10%-13.6k [-19.4k..-8.1k]  1.000
```

### Away: Max profit's choices

```text
=== overnight — 3 segments, 20 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x30                     949     6.9k    13.6k     1.9k     9.2k    17.3k     8.3k      949
away_nodip             -423     4.2k    13.2k      292     6.3k    17.1k     6.8k     -423
away_1win             -1.4k     4.1k    12.8k     -405     6.5k    16.2k     6.3k    -1.4k
away_nodip_1win       -2.1k     1.7k    11.0k    -1.4k     4.0k    14.8k     4.7k    -2.1k
away_roi3              1.0k     6.4k    13.1k     1.9k     8.5k    16.5k     7.9k     1.0k
away_roi15             -209     4.2k    11.1k      686     6.6k    15.2k     6.3k     -209

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                             6.9k   11.7k   59%   14%   73%   13%  -3.8%   1.2%   95%    65%                             
  away_nodip                      4.2k   11.4k   67%   21%   88%   18%  -4.6%   2.7%   95%    70%    -2.8k [-6.0k..410]  0.950
  away_1win                       4.1k   11.0k   55%   18%   73%    9%  -4.1%   1.6%   95%    74%    -2.8k [-6.1k..-69]  0.976
  away_nodip_1win                 1.7k   10.9k   61%   26%   87%   13%  -5.8%   3.0%   95%    79%  -5.2k [-7.8k..-2.0k]  1.000
  away_roi3                       6.4k   11.5k   57%   15%   72%   14%  -3.9%   1.9%   95%    66%     -534 [-2.1k..652]  0.761
  away_roi15                      4.2k   10.0k   58%   18%   76%   11%  -5.3%   2.1%   95%    55%   -2.7k [-4.6k..-813]  1.000

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                            17.3k   20.0k   71%   10%   81%   49%  -3.4%   0.0%   95%    65%                             
  away_nodip                     17.1k   20.7k   82%   12%   94%   60%  -4.1%   0.2%   95%    69%    -210 [-3.3k..2.9k]  0.549
  away_1win                      16.2k   20.2k   68%   12%   81%   48%  -4.8%   1.1%   95%    73%   -1.1k [-5.0k..1.5k]  0.690
  away_nodip_1win                14.8k   20.2k   76%   17%   93%   57%  -6.3%   0.7%   95%    77%    -2.5k [-5.6k..585]  0.940
  away_roi3                      16.5k   19.4k   70%   11%   81%   47%  -3.7%   0.0%   95%    66%     -776 [-2.0k..347]  0.895
  away_roi15                     15.2k   18.8k   70%   12%   82%   47%  -3.9%   0.0%   95%    55%   -2.1k [-3.8k..-658]  1.000
```

### Active

```text
=== active — 3 segments, 453 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x00                    3.5k     8.8k    12.0k     5.0k    11.9k    16.6k     9.6k     3.5k
x30                   -1.1k    16.5k    44.1k     3.6k    25.0k    57.7k    24.3k    -1.1k
act_exit8               338    15.5k    30.3k     3.5k    25.6k    46.1k    20.2k      338
act_exit12             2.9k    18.4k    37.2k     6.5k    31.5k    53.1k    24.9k     2.9k
act_exit24             1.8k     7.5k    32.6k     3.2k    19.9k    49.2k    19.0k     1.8k
act_simonly12          6.6k    22.7k    42.3k     8.2k    28.7k    53.7k    27.1k     6.6k
act_b4e12              2.4k    13.8k    35.0k      853    24.5k    53.5k    21.7k      853
act_lowvol             -987    13.8k    45.3k     3.0k    25.8k    55.5k    23.7k     -987
deep90                -1.9k    14.9k    44.2k     4.1k    26.3k    57.6k    24.2k    -1.9k
hist72                 2.9k    15.6k    37.0k     6.1k    26.2k    52.0k    23.3k     2.9k
rp4                   -1.5k    13.7k    39.0k     1.2k    23.2k    53.7k    21.5k    -1.5k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                             8.8k   11.7k   80%    9%   90%   71%  -2.6%   0.4%   99%     9%  -7.8k [-14.7k..-469]  0.982
  x30                            16.5k   31.0k   76%   14%   90%   28%  -2.9%   3.0%   99%    46%                             
  act_exit8                      15.5k   25.2k   79%    9%   89%   37%  -2.7%   7.0%   99%    61%  -1.0k [-12.0k..7.6k]  0.554
  act_exit12                     18.4k   24.7k   81%    8%   89%   41%  -2.4%   7.8%   99%    64%   1.9k [-9.5k..10.6k]  0.353
  act_exit24                      7.5k   11.3k   81%    7%   87%   39%  -2.1%   5.5%   99%    59% -9.1k [-18.0k..-1.7k]  0.996
  act_simonly12                  22.7k   27.4k   83%    6%   89%   37%  -0.9%   1.8%   99%    46%    6.2k [-193..12.3k]  0.028
  act_b4e12                      13.8k   21.7k   84%   11%   95%   58%  -4.0%   3.9%   99%    60%  -2.8k [-14.0k..5.0k]  0.682
  act_lowvol                     13.8k   28.3k   72%   15%   88%   27%  -3.3%   3.3%   99%    49%    -2.7k [-5.9k..220]  0.966
  deep90                         14.9k   30.0k   75%   15%   91%   29%  -2.8%   2.1%   99%    43%   -1.6k [-6.2k..3.5k]  0.731
  hist72                         15.6k   27.1k   77%   14%   91%   30%  -2.9%   1.4%   98%    34%    -895 [-7.5k..5.9k]  0.599
  rp4                            13.7k   28.1k   76%   14%   90%   28%  -2.9%   2.9%   99%    49%   -2.8k [-6.5k..1.9k]  0.904

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x00                            16.6k   19.3k   89%    5%   95%   85%  -1.0%   0.3%   99%     9%-41.1k [-47.9k..-34.4k]  1.000
  x30                            57.7k   68.2k   88%    7%   95%   71%  -1.0%   2.1%   99%    42%                             
  act_exit8                      46.1k   56.2k   90%    5%   95%   77%  -0.6%   6.0%   99%    58%-11.6k [-21.9k..-2.3k]  0.993
  act_exit12                     53.1k   60.8k   90%    5%   95%   75%   0.0%   3.5%   99%    64%  -4.6k [-15.6k..4.5k]  0.812
  act_exit24                     49.2k   51.3k   93%    2%   95%   81%   0.0%   5.4%   99%    56%  -8.5k [-21.2k..3.9k]  0.897
  act_simonly12                  53.7k   59.0k   92%    4%   95%   79%   0.0%   2.9%   99%    45%  -4.0k [-11.7k..2.8k]  0.860
  act_b4e12                      53.5k   59.3k   93%    5%   97%   86%   0.0%   2.7%   99%    60%  -4.2k [-15.3k..4.3k]  0.807
  act_lowvol                     55.5k   67.9k   87%    7%   94%   71%  -1.5%   2.1%   99%    44%   -2.2k [-5.6k..1.5k]  0.888
  deep90                         57.6k   69.8k   89%    7%   96%   76%  -1.1%   2.0%   99%    41%    -146 [-3.5k..3.3k]  0.515
  hist72                         52.0k   60.2k   87%    6%   93%   72%  -0.7%   0.6%   99%    33% -5.7k [-10.9k..-1.0k]  0.992
  rp4                            53.7k   64.7k   88%    7%   95%   72%  -1.4%   0.9%   99%    44%   -4.0k [-9.3k..1.9k]  0.907
```

### Active: evidence over days

```text
=== active — 3 segments, 493 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
x30                   -1.4k    15.7k    43.1k     3.7k    24.7k    57.5k    23.9k    -1.4k
long72                 3.1k    12.3k    22.6k     3.6k    16.3k    29.7k    14.6k     3.1k
long168                2.5k    10.0k    17.9k     4.1k    14.2k    23.2k    12.0k     2.5k
long336                2.1k     8.5k    14.7k     3.7k    11.3k    18.2k     9.7k     2.1k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                            15.7k   30.3k   75%   14%   89%   27%  -2.8%   3.0%   99%    46%                             
  long72                         12.3k   18.0k   75%   10%   85%   27%  -2.6%   0.7%   95%    20%   -3.4k [-9.3k..2.7k]  0.854
  long168                        10.0k   14.5k   74%   10%   85%   28%  -2.3%   0.6%   89%    14%  -5.7k [-13.2k..1.2k]  0.947
  long336                         8.5k   11.6k   71%    9%   81%   28%  -2.5%   0.6%   78%    11%  -7.2k [-14.6k..-377]  0.980

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  x30                            57.5k   67.9k   88%    6%   94%   71%  -1.0%   2.1%   99%    42%                             
  long72                         29.7k   34.1k   84%    6%   90%   68%  -0.9%   0.6%   92%    17%-27.8k [-32.5k..-22.9k]  1.000
  long168                        23.2k   26.2k   82%    5%   88%   67%  -0.1%   0.7%   84%    13%-34.3k [-41.5k..-27.4k]  1.000
  long336                        18.2k   20.4k   80%    6%   86%   63%  -0.9%   0.5%   70%     9%-39.3k [-46.3k..-32.9k]  1.000
```

