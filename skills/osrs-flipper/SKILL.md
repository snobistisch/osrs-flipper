---
name: osrs-flipper
description: Read Old School RuneScape Grand Exchange market signals from the local osrs-flipper tool. Use when asked what to flip, what to buy and hold, whether an item has crashed, or to report on open positions. Never invents prices — every number comes from the tool.
---

# OSRS Grand Exchange flipper

A local Python tool that ranks Grand Exchange flips and tracks long-horizon
merch positions. You call it and report what it says. You do not estimate
prices, you do not recall them from training data, and you do not fill a gap
with a plausible number.

Set `FLIPPER` to wherever the repository is checked out. All commands are run
from that directory.

## Commands

| Ask | Command |
|-----|---------|
| What should I actively flip now? | `python3 agent.py flips --json --capital <gp> --account members --strategy active` |
| What should I leave overnight? | `python3 agent.py flips --json --capital <gp> --account members --strategy overnight --overnight-hours 8` |
| What makes the most per flip, however long it takes? | `python3 agent.py flips --json --capital <gp> --account members --strategy profit` |
| What should I buy and hold? | `python3 agent.py merch --json` |
| Anything new since last time? | `python3 agent.py watch` |
| What am I holding? | `python3 agent.py portfolio --json` |
| Is the tool healthy? | `python3 agent.py status` |

`--capital` accepts how players write it: `250k`, `1.5m`, `2b`. Members is the
default and coherently means 8 slots plus members items. `--account
free-to-play` coherently means 3 slots and F2P items only.

## Reading the output

**`gp_per_slot_hour` is the ranking number.** It is expected profit per Grand
Exchange offer slot per hour, not per flip. A 200k margin that takes six hours
loses to a 20k margin that clears in twenty minutes, and that is the whole
point of the metric.

That statement applies to `strategy: active`. For `strategy: overnight` —
shown to players as **Away**, and `--strategy away` works too — read
`ranking_value` as risk-adjusted expected profit over `horizon_hours` (the
hours until the player's next check: 1 to 12). Always report `p_fill`,
`p_stranded` and `downside_risk_gp` with an Away pick; fast recycling after
completion is not available while the player is offline. A warning starting
"away bid" means the buy is under today's price and fills only on a dip; say
so. Before the player leaves, tell them to keep listed sells and cancel
unfilled Active buys.

For `strategy: profit` — shown to players as **Max profit** — read
`ranking_value` as risk-adjusted expected profit per flip: one buy offer of
at most one buy limit (`quantity`), relisted as soon as it fills, with a
`horizon_hours` deadline of 24. It is not per hour, so a slow pick can rank
first; `gp_per_slot_hour` is still there for reference but is not the
ranking. Report a profit pick with its time band, `p_fill` (whole quantity
bought and sold within 24h; the rest is cancelled), `p_stranded` and
`downside_risk_gp` (stress cost of what may still be unsold at the
deadline). If the P50 is past 24 hours, say that the typical trip does not
finish and the profit already assumes the remainder is cancelled. Do not
compare a profit `ranking_value` with an active one: different units.

**Never quote one ETA for an active or profit pick.** Report the band
`round_trip_p50_seconds` (typical) to `round_trip_p90_seconds` (one trip in
ten takes longer), plus `p_fill`: the chance the whole quantity is bought and
sold within `horizon_hours`. All three come from one distribution. Tell the
player to re-check the live margin and reprice or cancel if nothing has bought
after `reprice_check_seconds`. At `cancel_by_seconds` a profit pick is
cancelled, whatever is left. An active pick is not: the rest of the *buy* is
cancelled, and what was bought stays listed at the sell price until
`keep_sell_listed_hours` (12) after the offer was placed; only then is the
unsold rest sold at the going price. For an Away pick the same field (16) is
counted from the player's return. Selling stock off at the deadline was the
largest single loss in the backtest, so do not advise it earlier.
`round_trip_seconds` equals the median and is kept only for older consumers.

**`replay` is the evidence a funded row rests on.** Before a row gets any
bank, its exact offer (prices, quantity, deadline) is replayed on the item's
own last day of 5-minute trading: a buy fills only where sellers traded below
its price, a sell only where buyers traded above it, and stock unsold at the
deadline is sold at the going instant-sell price. `replay.profit` is the mean
result per offer, `profit_older_half` and `profit_newer_half` the same for
the two halves of that window, `completion_rate` how often the whole quantity
went round, `loss_rate` how often it lost money. For `profit` and
`overnight` rows `profit_week` is the same offer replayed on the item's last
week of 1-hour trading (its weaker half; `null` for active rows and where it
was not replayed). A row is funded only when both halves, and the week where
there is one, were profitable, and for such a row `expected_profit` and the
ranking are the weakest of those results, not margin times
quantity. `replay: null` means the item's recent buckets were not read; such
a row is never funded. `plan_reason` says whether slots or the bank decided
the plan; pass it on in one sentence.

Say what this is not: it is measured on public trades, not on the player's
own fills. How much of the passing volume reaches one offer is an assumption
(`docs/audit-2026-11.md`), so present `expected_profit` as what the offer
would have made on recent trading under that assumption, never as a
forecast. Offers are sized on 30% of the volume that trades through their
price by default (`--order-size large`, the rate real offers filled at), or
on 15% or a queue share with `balanced` or `careful`, in every strategy
(`docs/model.md` "Order size" and "Live fills"): where the real share is far
lower the larger sizes lost money in the backtest, so if the player reports
offers filling slower than the time band, say that the size was too large
rather than repeating the plan.

**`gp_per_slot_hour_before_shrinkage` is the raw estimate** of the rate
model, and only means something on a row without `replay`. There, when the
two are far apart, the raw number was mostly the thinness of the data. Say so
rather than quoting the bigger one.

**`edge_probability`** is the probability that the item's true score beats the
market-wide average, after shrinkage. Below about 0.6, present it as a coin
flip.

**Only rows with `quantity` above 0 are the plan.** `flips` returns the funded
slots first, then further candidates with `quantity: 0` and `capital_needed: 0`.
Present those as alternatives, never as positions to open.

**`capital_needed` is the cash to hold, not just the buy offer.** For an Old
School bond it includes `bond_fee` per unit: bonds pay no GE tax, but each one
costs 10% to make tradeable again, and that cash must be available.

**`noise_probability` on a trend is the number to read first.** It is the share
of items with *no trend at all* that would look at least this trendy. An item
showing `+57%/yr` with `noise_probability: 0.41` has not been shown to be
trending — four in ten trendless items look like that. Report the rate and the
noise together or not at all.

**`direction: SIDEWAYS` on a big-looking rate is not a bug.** It is the tool
declining to call a wandering price a trend. Do not talk the user past it.

**`volume_change_vs_market`, not `volume_change_6m`.** The whole market's volume
drifts; the raw number was down 50–86% on every item measured. Only the
market-adjusted figure says anything about one item's supply.

**`warnings` are not decoration.** If a row carries warnings, they go in the
answer next to the number.

**Portfolio values can be unknown.** A missing quote produces `null` for
`current_price`, `net_of_tax`, `pnl` and `pnl_pct`. If `total_pnl_partial` is
true, the total excludes these positions. Never treat an unknown value as zero
or replace it with the purchase price.

## Reporting

Lead with the answer. One or two lines when nothing much happened; never a
table when a sentence will do.

- Prices in gp with player shorthand: `2.4m`, `365 gp`.
- Name the item and its id the first time it appears.
- No investment advice, no urgency, no "act fast". This is a game economy and
  the tool is a calculator.

If the tool returns nothing for `watch`, that means nothing crossed a
threshold. Reply `[SILENT]` and send no message.

If a command fails or the API is unreachable, say exactly that and stop. Do not
substitute remembered prices. `python3 agent.py status` tells you how stale the
caches are.

## What not to do

- Do not run `collect.py` yourself. It is a long-lived poller with its own cron
  entry; starting a second one doubles the request rate for nothing.
- Do not raise the fetch rate to "get fresher data". The bulk routes are cached
  at the wiki's own TTLs and polling faster returns identical bytes.
- Do not add positions to the portfolio unless the user says they bought
  something. `portfolio add` records a real trade, not a suggestion.
- Do not compare `gp_per_slot_hour` against `merch_score`. Different horizons,
  different units, no common scale.
