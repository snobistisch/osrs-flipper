# December 2026 — held-out period, 17 November – 1 December 2026

One run, after the test was written down in the addendum of [`../audit-2026-11.md`](../audit-2026-11.md#addendum-december-2026). Names as in [`tuning.md`](tuning.md).


## Results

### Max profit and Away

```text
=== overnight — 4 segments, 26 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
live_before            -460     3.9k    11.7k      947     6.9k    16.1k     6.5k     -460
before                -1.5k     3.4k    11.9k     -247     5.9k    16.2k     6.0k    -1.5k
new                    2.0k     5.5k    10.8k     2.8k     7.3k    13.0k     6.9k     2.0k
new_only_evidence      1.0k     3.5k     7.9k     1.7k     5.0k    10.2k     4.9k     1.0k
new_only_patience       490     6.5k    13.0k     1.4k     8.2k    16.7k     7.7k      490
new_x00                1.9k     3.1k     3.6k     2.5k     3.7k     4.1k     3.2k     1.9k
new_x15                1.9k     5.3k     7.3k     2.7k     6.7k     8.6k     5.4k     1.9k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  live_before                     3.9k   11.5k   57%   19%   76%   10%  -3.1%   1.7%  100%    70%                             
  before                          3.4k   11.4k   60%   19%   79%    8%  -4.0%   1.6%  100%    70%    -548 [-4.8k..3.8k]  0.577
  new                             5.5k    7.1k   77%    5%   82%   19%  -0.0%   0.5%   98%    37%    1.6k [-3.8k..6.8k]  0.282
  new_only_evidence               3.5k    7.7k   67%   15%   82%   13%  -3.0%   1.0%   91%    30%    -392 [-5.5k..4.5k]  0.557
  new_only_patience               6.5k    9.8k   68%    9%   78%   20%  -3.4%   1.5%  100%    72%    2.5k [-2.0k..7.2k]  0.137
  new_x00                         3.1k    3.3k   80%    4%   83%   61%   0.0%   0.2%   95%     9%    -845 [-5.2k..3.6k]  0.628
  new_x15                         5.3k    6.1k   81%    3%   84%   39%   0.0%   0.6%   97%    22%    1.4k [-3.9k..6.6k]  0.314

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  live_before                    16.1k   22.9k   73%   13%   86%   41%  -4.4%   1.3%  100%    70%                             
  before                         16.2k   23.1k   74%   13%   87%   42%  -4.4%   0.8%  100%    70%     144 [-4.5k..4.7k]  0.455
  new                            13.0k   14.3k   85%    2%   88%   61%   0.0%   0.6%   96%    34%   -3.1k [-8.9k..2.8k]  0.830
  new_only_evidence              10.2k   14.2k   75%   11%   87%   42%  -3.0%   1.0%   91%    30%   -5.9k [-12.0k..250]  0.967
  new_only_patience              16.7k   20.3k   79%    6%   86%   55%  -3.0%   0.6%  100%    71%     572 [-4.3k..5.0k]  0.381
  new_x00                         4.1k    4.3k   85%    3%   89%   81%   0.0%   0.0%   93%     9%-12.0k [-17.0k..-6.8k]  1.000
  new_x15                         8.6k    9.3k   85%    4%   89%   75%   0.0%   0.6%   94%    20% -7.5k [-13.0k..-1.8k]  0.998

=== profit — 4 segments, 77 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
live_before           -4.3k     6.0k    32.6k    -3.1k    10.1k    37.9k    13.2k    -4.3k
before                -2.2k     9.0k    33.4k    -1.3k     9.2k    37.9k    14.3k    -2.2k
new                    3.7k    14.4k    25.3k     5.5k    16.2k    32.6k    16.3k     3.7k
new_only_evidence      3.7k    14.4k    25.3k     5.5k    16.2k    32.6k    16.3k     3.7k
new_only_patience     -2.2k     9.0k    33.4k    -1.3k     9.2k    37.9k    14.3k    -2.2k
new_x00                4.4k    12.6k    20.4k     6.0k    14.4k    25.4k    13.9k     4.4k
new_x15                4.9k    12.4k    26.8k     6.1k    15.1k    33.6k    16.5k     4.9k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  live_before                     6.0k   16.7k   66%   22%   88%   11% -11.0%   4.4%  100%    95%                             
  before                          9.0k   19.9k   66%   23%   89%   17% -12.4%   3.7%  100%    95%    3.0k [-1.4k..8.0k]  0.108
  new                            14.4k   18.7k   87%    8%   95%   37%  -2.1%   2.8%  100%    84%   8.4k [-1.2k..17.9k]  0.045
  new_only_evidence              14.4k   18.7k   87%    8%   95%   37%  -2.1%   2.8%  100%    84%   8.4k [-1.2k..17.9k]  0.045
  new_only_patience               9.0k   19.9k   66%   23%   89%   17% -12.4%   3.7%  100%    95%    3.0k [-1.4k..8.0k]  0.108
  new_x00                        12.6k   14.2k   89%    5%   94%   66%  -0.3%   0.3%   99%    44%   6.6k [-2.0k..15.7k]  0.071
  new_x15                        12.4k   16.5k   87%    8%   94%   44%  -2.0%   3.4%  100%    72%   6.4k [-3.4k..15.9k]  0.095

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  live_before                    37.9k   46.9k   82%   12%   94%   39%  -4.7%   1.3%  100%    94%                             
  before                         37.9k   48.3k   84%   12%   95%   38%  -5.7%   1.4%  100%    94%       6 [-6.7k..5.8k]  0.522
  new                            32.6k   37.3k   90%    7%   97%   70%  -1.7%   1.6%   99%    85%  -5.3k [-13.3k..3.6k]  0.883
  new_only_evidence              32.6k   37.3k   90%    7%   97%   70%  -1.7%   1.6%   99%    85%  -5.3k [-13.3k..3.6k]  0.883
  new_only_patience              37.9k   48.3k   84%   12%   95%   38%  -5.7%   1.4%  100%    94%       6 [-6.7k..5.8k]  0.522
  new_x00                        25.4k   26.5k   95%    2%   98%   88%   0.4%   0.0%   98%    39%-12.5k [-19.7k..-5.4k]  1.000
  new_x15                        33.6k   36.7k   93%    4%   97%   79%   0.0%   0.5%   99%    73%  -4.2k [-10.3k..2.6k]  0.894
```

### Active

```text
=== active — 4 segments, 635 decisions
method               s_0.03   s_0.10   s_0.30   t_0.03   t_0.10   t_0.30     mean      min
live_before           -1.8k    12.3k    33.9k     1.6k    18.2k    51.3k    19.2k    -1.8k
before                 -257    15.5k    38.5k     3.3k    22.8k    52.0k    22.0k     -257
new                    8.4k    24.9k    41.9k    11.2k    30.7k    54.1k    28.5k     8.4k
new_x00                4.8k     8.1k    12.0k     6.0k    11.4k    15.9k     9.7k     4.8k
new_x15                6.8k    16.3k    28.8k     9.8k    23.3k    38.9k    20.6k     6.8k

  [strict_0.10]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  live_before                    12.3k   27.4k   74%   16%   90%   28%  -3.4%   2.4%   99%    46%                             
  before                         15.5k   29.0k   75%   14%   89%   30%  -2.9%   1.4%   99%    45%      3.3k [593..6.1k]  0.010
  new                            24.9k   28.0k   84%    5%   89%   41%  -0.1%   1.4%   99%    46%   12.6k [9.5k..15.8k]  0.000
  new_x00                         8.1k    9.1k   86%    4%   90%   75%   0.0%   0.4%   99%     9%     -4.2k [-8.9k..67]  0.973
  new_x15                        16.3k   19.9k   84%    6%   89%   60%  -0.5%   2.7%   99%    30%   4.1k [-2.3k..10.4k]  0.102

  [touch_0.30]  method              gp/h patient   win  loss  fill  done  p5roi  maxDD slots deploy         vs base [95%]      p
  live_before                    51.3k   61.3k   87%    7%   94%   71%  -1.4%   1.9%   99%    42%                             
  before                         52.0k   62.6k   87%    7%   94%   71%  -1.4%   2.0%   99%    42%     724 [-2.3k..3.2k]  0.281
  new                            54.1k   57.4k   92%    3%   95%   77%   0.0%   1.5%   99%    44%    2.8k [-3.0k..8.5k]  0.181
  new_x00                        15.9k   16.5k   92%    2%   94%   89%   0.0%   0.3%   99%     9%-35.4k [-42.4k..-29.0k]  1.000
  new_x15                        38.9k   41.2k   93%    2%   95%   85%   0.0%   1.9%   99%    27%-12.3k [-19.1k..-5.9k]  1.000
```

### Mean of the six assumptions, paired day bootstrap

```text
active     new                  vs live_before    28.5k vs   19.2k  diff    9.3k [5.5k .. 12.7k]  one-sided p 0.0000  (14 days)
active     before               vs live_before    22.0k vs   19.2k  diff    2.7k [1.3k .. 4.3k]  one-sided p 0.0000  (14 days)
overnight  new                  vs live_before     6.9k vs    6.5k  diff     388 [-4.2k .. 5.2k]  one-sided p 0.4400  (13 days)
overnight  new_only_evidence    vs live_before     4.9k vs    6.5k  diff   -1.6k [-6.0k .. 2.9k]  one-sided p 0.7674  (13 days)
overnight  new_only_patience    vs live_before     7.7k vs    6.5k  diff    1.2k [-2.8k .. 5.0k]  one-sided p 0.2680  (13 days)
overnight  before               vs live_before     6.0k vs    6.5k  diff    -559 [-4.0k .. 2.9k]  one-sided p 0.6164  (13 days)
profit     new                  vs live_before    16.3k vs   13.2k  diff    3.1k [-2.9k .. 9.3k]  one-sided p 0.1606  (13 days)
profit     new_only_evidence    vs live_before    16.3k vs   13.2k  diff    3.1k [-2.9k .. 9.3k]  one-sided p 0.1606  (13 days)
profit     new_only_patience    vs live_before    14.3k vs   13.2k  diff    1.1k [-1.2k .. 3.1k]  one-sided p 0.1548  (13 days)
profit     before               vs live_before    14.3k vs   13.2k  diff    1.1k [-1.2k .. 3.1k]  one-sided p 0.1548  (13 days)
active     new                  vs before         28.5k vs   22.0k  diff    6.5k [3.3k .. 9.7k]  one-sided p 0.0002  (14 days)
overnight  new                  vs before          6.9k vs    6.0k  diff     946 [-2.7k .. 4.4k]  one-sided p 0.3058  (13 days)
profit     new                  vs before         16.3k vs   14.3k  diff    2.0k [-4.3k .. 8.3k]  one-sided p 0.2730  (13 days)
```

