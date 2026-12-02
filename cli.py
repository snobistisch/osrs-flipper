"""Ranked flips as a plain terminal table.

Usage: python3 cli.py [--capital N] [--account members|free-to-play]
                      [--strategy active|overnight|profit] [--overnight-hours N]
                      [--max-age S] [--min-vol N] [--min-roi F] [--min-depth N]

The filter flags now narrow what is *displayed*. They no longer decide what
gets scored: everything tradable is scored and shrunk first, so hiding rows
never reorders the ones that remain.
"""
from __future__ import annotations

import argparse
from dataclasses import replace
import sys
import time

import api
import archive
import engine
import exemptions
import filters
import journal
import merch


def _non_negative_int(text):
    value = int(text)
    if value < 0:
        raise argparse.ArgumentTypeError("must be zero or more")
    return value


def parse_args(argv):
    p = argparse.ArgumentParser(
        description="Build an executable GE plan for active trading or for "
                    "time away (an errand, work, overnight)")
    p.add_argument("--capital", type=engine.parse_gp, default=1_000_000,
                   help="gp available across all slots, e.g. 250k or 1.5m")
    p.add_argument("--account", choices=[value.value for value in
                                         engine.AccountType],
                   default=engine.DEFAULT_ACCOUNT.value,
                   help="coherent account profile; members is the default "
                        "and implies 8 slots plus members items")
    p.add_argument("--strategy", choices=[value.value for value in
                                          engine.TradeMode] + ["away"],
                   default=engine.DEFAULT_TRADE_MODE.value,
                   help="active: you are watching and relist at once, ranked "
                        "on slot turnover. away (= overnight): the buy rests "
                        "unattended for --overnight-hours, then you sell. "
                        "profit: the most risk-adjusted gp per flip (one buy "
                        "limit), however long it takes up to 24h")
    p.add_argument("--overnight-hours", type=float,
                   default=engine.DEFAULT_OVERNIGHT_HOURS,
                   help="hours until you next check the GE in away mode "
                        "(default: 8; presets 1, 2, 4, 6, 8, 10, 12)")
    p.add_argument("--order-size", choices=list(engine.ORDER_SIZES),
                   default=engine.DEFAULT_ORDER_SIZE,
                   help="order size: the share of the volume trading "
                        "through an offer's price it is sized on (careful 0, "
                        "balanced 15%%, large 30%%). Larger orders earn more "
                        "if your offers fill quickly and lose more if they do "
                        "not. Default large, the rate real offers filled at; "
                        "on the held-out fortnight of December 2026 the "
                        "larger sizes earned more in every strategy")
    p.add_argument("--top", type=_non_negative_int, default=20,
                   help="rows to show")
    p.add_argument("--deep", type=_non_negative_int, default=15,
                   help="deep-check this many top candidates against 14 days "
                        "of /timeseries history (0 disables). Three times this "
                        "many are actually fetched, so the deep stage can "
                        "reorder rather than just confirm.")
    p.add_argument("--mode", choices=("flip", "crash"), default="flip",
                   help="flip ranks by the selected strategy objective; crash lists the "
                        "deep-checked candidates standing furthest from their "
                        "own 14-day median, ranked by how tradable the "
                        "recovery is. Both read the same fetch. For the "
                        "long-horizon merch view run: python3 agent.py merch")
    p.add_argument("--archive", default=None,
                   help="tick archive to smooth volume estimates with "
                        "(default: use it if cache/ticks.db exists)")
    p.add_argument("--no-archive", action="store_true",
                   help="ignore the tick archive even if present")

    p.add_argument("--bank-risk", type=int, default=filters.DEFAULT_BANK_RISK_PERCENT,
                   metavar="PERCENT",
                   help="most of the bank one new offer may lock (default: 25)")

    view = p.add_argument_group(
        "display filters", "Each one replaces the automatic value of the same "
                           "gate. They hide rows and steer which rows are "
                           "deep-checked; they do not reorder what is left.")
    view.add_argument("--max-age", type=int, default=None,
                      help="max seconds since the OLDER of the two quotes")
    view.add_argument("--min-vol", type=int, default=None,
                      help="min units traded on the thin side per 1h")
    view.add_argument("--min-roi", type=float, default=None,
                      help="min net ROI per flip, e.g. 0.01 = 1%%")
    view.add_argument("--min-depth", type=int, default=None,
                      help="min gp of undercut room")
    view.add_argument("--min-price", type=engine.parse_gp, default=None,
                      help="min buy price per item, e.g. 100 or 5k")
    view.add_argument("--max-price", type=engine.parse_gp, default=None,
                      help="max buy price per item, e.g. 10k or 1m")
    view.add_argument("--tax-free", action="store_true",
                      help="only flips that pay zero GE tax: sells under "
                           "50 gp and items in tax_exempt.json")
    view.add_argument("--no-bots", action="store_true",
                      help="hide bot-supplied f2p staples: free-to-play, buy "
                           "limit over 10,000, under 100 gp")
    return p.parse_args(argv)


def config_from(opts, nature_cost: int) -> filters.FilterConfig:
    """The automatic selection policy, with any explicit flag on top."""
    if not 10 <= opts.bank_risk <= 100:
        raise ValueError("--bank-risk must be between 10 and 100 percent")
    config = filters.FilterConfig(
        capital=opts.capital, account=engine.AccountType(opts.account),
        trade_mode=engine.TradeMode(opts.strategy),
        overnight_hours=opts.overnight_hours,
        nature_rune_cost=nature_cost,
        calibration=engine.with_order_size(engine.DEFAULT_CALIBRATION,
                                           opts.order_size))
    config = filters.automatic_profile(config, opts.bank_risk)
    explicit = {
        "max_quote_age": opts.max_age, "min_thin_volume_1h": opts.min_vol,
        "min_roi": opts.min_roi, "min_undercut_depth": opts.min_depth,
        "min_price": opts.min_price, "max_price": opts.max_price,
        "tax_free_only": True if opts.tax_free else None,
        "hide_botted": True if opts.no_bots else None,
    }
    return replace(config, **{name: value for name, value in explicit.items()
                              if value is not None})


def _capture_note(config) -> str:
    """What an offer's size rests on, for the note under the table."""
    share = (config.calibration.crossing_capture_share
             if config.trade_mode is engine.TradeMode.ACTIVE
             else config.calibration.resting_capture_share)
    if share <= 0:
        return ""
    return (" (offers are sized on {:.0%} of the volume that trades "
            "through their price; an offer that fills slower than its time "
            "band was sized too large)".format(share))


def print_crash_table(result, opts):
    """The same rows, read for dislocation instead of for throughput."""
    crashed = [(row, merch.crash_context(row)) for row in result.rows]
    crashed = [(row, ctx) for row, ctx in crashed
               if ctx.signal is not None and ctx.signal.score > 0]
    if not crashed:
        print("Nothing among the {} deep-checked candidates is standing far "
              "enough from its own median to call. That is the normal state of "
              "the market.".format(result.deep_checked))
        return
    crashed.sort(key=lambda pair: -pair[1].recovery)

    header = "{:<26} {:>9} {:>8} {:>7} {:>6} {:>8} {:>16} {:>9}"
    print(header.format("ITEM", "BUY", "VS 14D", "VOL", "FILL", "REVERTS",
                        "BADGE", "RECOVERY"))
    for row, ctx in crashed[:opts.top]:
        print("{:<26.26} {:>9,} {:>7.0f}% {:>6.1f}x {:>5.0f}% {:>8} {:>16} "
              "{:>9.0f}".format(
                  row.name, row.buy, ctx.signal.depth * 100, ctx.volume_ratio,
                  (row.fill_share or 0) * 100,
                  "yes" if row.mean_reverting else "no",
                  merch.BADGE_LABELS[ctx.signal.kind], ctx.recovery))
    print()
    print("RECOVERY ranks depth by how much of it you can actually trade: a "
          "70% collapse nobody deals in scores below a 25% dip on a liquid "
          "item that mean-reverts. This covers the candidates the ranking "
          "deep-checked, not every item in the game — scanning all of them "
          "would mean the per-item polling the wiki asks people not to do.")


def print_table(result, opts, config, exempt, nature_cost, archive_note):
    profit = config.trade_mode is engine.TradeMode.PROFIT
    relist = config.trade_mode is not engine.TradeMode.OVERNIGHT
    print("Budget {} gp across {} slots | {} tax-exempt items loaded | "
          "nature rune {} gp | {}".format(
              engine.format_gp(opts.capital), config.slots, len(exempt),
              nature_cost, archive_note))
    if exempt.unmatched_names:
        print("  tax_exempt.json has {} names no item matched: {}".format(
            len(exempt.unmatched_names), ", ".join(exempt.unmatched_names[:5])))
    print("Scored:  " + "  ->  ".join(
        "{} {}".format(v, k) for k, v in result.funnel.items() if v))
    if result.deep_checked:
        print("Deep-checked against 14d history: {}".format(result.deep_checked))
    shrink = result.shrinkage
    if shrink is not None and shrink.applied:
        if not shrink.informative:
            print("Shrinkage: every difference between these scores is within "
                  "estimation noise — today's ranking is not meaningful.")
        else:
            print("Shrinkage: market-wide mean {} {}; scores are pulled "
                  "toward it, hardest where volume is thinnest.".format(
                      engine.format_gp(int(shrink.prior_mean_gp)),
                      "gp per flip" if profit else "gp/slot/h"))
    hidden = {k: v for k, v in result.hidden.items() if v and k != "shown"}
    if hidden:
        print("Hidden by quality gates:  " + "  ".join(
            "{} {}".format(v, k) for k, v in hidden.items()))
    if result.selection is not None:
        funded = sum(1 for row in result.rows if row.allocated_quantity)
        print("Plan: {} of {} slots funded, {} of {} gp committed — {}.".format(
            funded, config.slots,
            engine.format_gp(sum(row.allocated_capital or 0
                                 for row in result.rows)),
            engine.format_gp(config.capital),
            filters.plan_reason(result.selection, config.trade_mode)))
    print()
    if not result.rows:
        print("Nothing to show. Loosen the display filters, or the market is "
              "genuinely offering nothing right now.")
        return

    metric = ("EV/SLOT/H" if config.trade_mode is engine.TradeMode.ACTIVE
              else "PROFIT/FLIP" if profit else "HORIZON EV")
    header = ("{:<24} {:>8} {:>8} {:>7} {:>6} {:>7} {:>8} {:>13} {:>7} {:>11}")
    timing = "TRIP P50-P90" if relist else "RETURN+SELL"
    probability = "P(TRIP)" if relist else "P(BUY)"
    print(header.format("ITEM", "BUY", "SELL", "MARGIN", "ROI", "QTY",
                        "COMMIT", timing, probability, metric))
    for row in result.rows[:opts.top]:
        value = (row.gp_per_slot_hour if config.trade_mode is
                 engine.TradeMode.ACTIVE else row.ranking_value)
        timing_value = ("{}-{}".format(
                            engine.format_duration(row.round_trip_p50_seconds
                                                   or row.expected_total_seconds),
                            engine.format_duration(row.round_trip_p90_seconds))
                        if relist else
                        "{:.0f}h+{:.0f}h".format(
                            row.horizon_hours, row.liquidation_hours))
        print("{:<24.24} {:>8,} {:>8,} {:>7,} {:>5.1f}% {:>7,} {:>8} "
              "{:>13} {:>6.0f}% {:>11,.0f}".format(
                  row.name, row.buy, row.sell, row.margin,
                  row.roi * 100, row.allocated_quantity or 0,
                  engine.format_gp(row.allocated_capital or 0),
                  timing_value,
                  row.p_fill * 100, value))
        if row.replay is not None:
            week = ("" if row.replay.long_profit is None else
                    "; {:,.0f} gp on its last {:.0f} days of 1h trading".format(
                        row.replay.long_profit,
                        config.calibration.long_replay_hours / 24))
            print("{:<24} · replayed on its last day of 5m trading: {:,.0f} gp "
                  "per offer ({:,.0f} older half, {:,.0f} newer), completed "
                  "{:.0%} of the time, lost money {:.0%}{}".format(
                      "", row.replay.mean_profit, row.replay.older_profit,
                      row.replay.newer_profit, row.replay.completion_rate,
                      row.replay.loss_rate, week))
        if relist and (row.allocated_quantity or 0) > 0:
            # Max profit: cancel what is left at its deadline. Active: only
            # the unfilled part of the buy; bought stock stays listed.
            late = ("Not sold by {}? cancel the rest".format(
                        engine.format_duration(row.cancel_by_seconds))
                    if profit else
                    "Buy not filled by {}? cancel its rest; keep the sell "
                    "listed up to {:.0f}h after placing".format(
                        engine.format_duration(row.cancel_by_seconds),
                        config.calibration.active_exit_hours))
            print("{:<24} · 80% done by {}; nothing bought after {}? re-check "
                  "the margin and reprice. {}"
                  .format("", engine.format_duration(row.round_trip_p80_seconds),
                          engine.format_duration(row.reprice_check_seconds),
                          late))
        if config.trade_mode is engine.TradeMode.OVERNIGHT:
            print("{:<24} · {:,.0f} expected bought by return; {:.0%} may remain "
                  "after {:.0f}h of selling (leave it listed, up to {:.0f}h "
                  "after your return); {:,.0f} gp stress downside".format(
                                      "", row.expected_buy_qty, row.p_stranded,
                                      row.liquidation_hours,
                                      config.calibration.away_exit_hours,
                                      row.downside_risk_gp))
        if profit:
            print("{:<24} · {:.0%} may still be unsold at the {:.0f}h deadline; "
                  "{:,.0f} gp stress downside; {:,.0f} gp/slot/h for "
                  "reference".format("", row.p_stranded, row.horizon_hours,
                                     row.downside_risk_gp, row.gp_per_slot_hour))
        for note in row.warnings:
            print("{:<24} · {}".format("", note))
    print()
    if config.trade_mode is engine.TradeMode.ACTIVE:
        print("TRIP P50-P90 = both sequential legs: the median and the time "
              "one trip in ten still exceeds. P(TRIP) is the chance the whole "
              "quantity is bought AND sold within {:.0f}h, from the same "
              "distribution. An ETA is a band, not a promise. EV/SLOT/H divides "
              "expected completed profit by expected slot occupancy — a slot "
              "freed in 20 minutes is worth more than one held for four hours "
              "at twice the margin. Stock that has not sold when the buy is "
              "cancelled stays listed, up to {:.0f}h after you placed the "
              "offer: selling it off at once is what cost most in the "
              "backtest.".format(config.horizon_hours,
                                 config.calibration.active_exit_hours))
        ranking_explanation = "EV/SLOT/H"
    elif profit:
        print("TRIP P50-P90 = both sequential legs: the median and the time "
              "one trip in ten still exceeds. P(TRIP) is the chance the whole "
              "quantity is bought AND sold within {:.0f}h; what is left then "
              "is cancelled. PROFIT/FLIP is risk-adjusted expected profit for "
              "one offer of at most one buy limit, after tax, fill odds, "
              "holding and update risk and the stress cost of inventory still "
              "unsold at the deadline. It is not divided by time: a slow flip "
              "can rank first, and its band says how slow.".format(
                  config.horizon_hours))
        ranking_explanation = "PROFIT/FLIP"
    else:
        print("RETURN+SELL = unattended buy horizon followed by a separate "
              "post-return liquidation window. HORIZON EV includes partial "
              "fills and the stress cost of inventory still unsold. A buy "
              "under today's price ('away bid') only fills on a dip and is "
              "only chosen for items that measurably bounce back. What has "
              "not sold in that window can stay listed, up to {:.0f}h after "
              "your return. Before you go: leave listed sells in place; "
              "cancel Active buys that have not filled.".format(
                  config.calibration.away_exit_hours))
        ranking_explanation = "HORIZON EV"
    print("Rows with a replay line are ranked on it: {} is what the exact "
          "offer earned when replayed on the item's own recent 5-minute "
          "buckets, taking the weaker half of that window{}. A buy fills "
          "only where sellers traded below your price, a sell only where "
          "buyers traded above it, and stock unsold at the deadline is "
          "sold at the instant-sell price. Only such rows are funded. "
          "This is measured on public trades, not on your fills: the "
          "share of passing volume that reaches your offer is an "
          "assumption until journal.py holds real offers{}.".format(
              ranking_explanation,
              (" and, for this strategy, the weaker half of its last {:.0f} "
               "days of 1-hour buckets".format(
                   engine.long_replay_window(config.trade_mode,
                                             config.calibration) / 24)
               if engine.long_replay_window(config.trade_mode,
                                            config.calibration) else ""),
              _capture_note(config)))
    print("MEASURED = the score before shrinkage; {} is after. Ranking hundreds "
          "of noisy estimates surfaces the biggest errors rather than the "
          "biggest values, so each score is pulled toward the market average "
          "by an amount set by how much volume it rests on. A wide gap means "
          "the measured number was mostly the thinness of the data.".format(
              ranking_explanation))


def main(argv=None):
    opts = parse_args(argv if argv is not None else sys.argv[1:])
    try:
        # Validate the profile before spending any API requests on it.
        config_from(opts, exemptions.NATURE_RUNE_FALLBACK)
    except ValueError as exc:
        print("Error: {}".format(exc), file=sys.stderr)
        return 2
    client = api.WikiClient()
    try:
        items = client.mapping()
        quotes = client.latest()
        activity_5m = client.interval("5m")
        activity_1h = client.interval("1h")
    except api.ApiError as exc:
        print("API error: {}".format(exc), file=sys.stderr)
        return 1

    exempt = exemptions.resolve(items)
    nature_cost = exemptions.nature_rune_cost(quotes)
    config = config_from(opts, nature_cost)

    store = None
    volume_lookup = None
    archive_note = "no tick archive (run collect.py to build one)"
    if not opts.no_archive:
        path = opts.archive or archive.DEFAULT_DB
        try:
            store = archive.Archive(path)
            summary = store.summary()
            if summary["buckets"]:
                volume_lookup = archive.volume_lookup(store)
                archive_note = "archive: {:.1f} days, {:,} bucket rows".format(
                    summary["days"], summary["buckets"])
            else:
                store.close()
                store = None
        except Exception as exc:               # a missing archive is not fatal
            archive_note = "archive unavailable ({})".format(exc)
            store = None

    def fetch(item_id):
        try:
            return client.timeseries(item_id, engine.HISTORY_TIMESTEP)
        except api.ApiError:
            return None

    def fetch_recent(item_id):
        try:
            return client.timeseries(item_id, engine.RECENT_EXECUTION_TIMESTEP)
        except api.ApiError:
            return None

    def fetch_long(item_id):
        # The week of 1-hour buckets Max profit and Away offers are replayed
        # on as well; asked only for rows the 5-minute replay let through.
        try:
            return client.timeseries(item_id, engine.LONG_REPLAY_TIMESTEP)
        except api.ApiError:
            return None

    try:
        result = filters.rank_flips(
            items, quotes, activity_5m, activity_1h, config, now=time.time(),
            fetch_history=fetch if opts.deep > 0 else None,
            top_k=opts.deep, exempt=exempt, volume_lookup=volume_lookup,
            fetch_recent=fetch_recent if opts.deep > 0 else None,
            # One 5-minute series per item serves the recent-execution
            # evidence, the measured reach and the replay.
            fetch_reach=fetch_recent if opts.deep > 0 else None,
            fetch_long=fetch_long if opts.deep > 0 else None,
            limit_used=journal.recent_limit_usage())
        if opts.mode == "crash":
            print_crash_table(result, opts)
        else:
            print_table(result, opts, config, exempt, nature_cost, archive_note)
    finally:
        if store is not None:
            store.close()
    return 0



if __name__ == "__main__":
    sys.exit(main())
