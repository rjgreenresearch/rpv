"""
Resilience Premium Valuation - runner.

Usage:
    python run.py                 # uses goods.csv / instruments.csv in this folder
    python run.py --draws 50000 --seed 7

Writes rpv_results.md (human-readable) and rpv_results.csv (machine-readable),
and prints a console digest. Reproducible: same seed -> identical output.
"""

import argparse
import os
import sys
from datetime import datetime, timezone

import config
import engine
import validate

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "outputs")

CONFIG = config.load("resilience")


def fmt(x):
    ax = abs(x)
    if ax >= 1000:
        return f"${x/1000:,.1f}B"
    return f"${x:,.0f}M"


def write_markdown(out, data, cfg):
    L = []
    L.append("# Resilience Premium Valuation - Results\n")
    L.append(f"Generated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} | "
             f"seed {cfg['seed']} | {cfg['n_draws']:,} draws | horizon {cfg['horizon_years']}y | "
             f"discount band {cfg['discount_rate']}\n")
    L.append("All values are present-value bands over the input and discount-rate priors, "
             "reported as median [p10, p90] in $M. A decision is HEDGE only where net "
             "resilience value is positive at the 10th percentile (sign robust). COLLECT DATA "
             "means positive in expectation but not robust; TRADE means open trade wins.\n")

    L.append("## Per-good decisions\n")
    L.append("| Good | Conf. | Decision | Instrument | Net resilience value (PV) | Unhedged exposure (PV) |")
    L.append("|---|---|---|---|---|---|")
    for r in sorted(data["results"], key=lambda r: r["priority_score"], reverse=True):
        g = r["good"]; nrv = r["nrv"]; ex = r["exposure"]
        L.append(f"| {g['name']} ({g['id']}) | {g['confidence']} | {r['decision']} | "
                 f"{r['chosen_instrument']} | {fmt(nrv['median'])} [{fmt(nrv['p10'])}, {fmt(nrv['p90'])}] | "
                 f"{fmt(ex['median'])} [{fmt(ex['p10'])}, {fmt(ex['p90'])}] |")
    L.append("")

    L.append("## Priority schedule (confidence-weighted, under capacity budget)\n")
    L.append(f"Capacity budget: {fmt(cfg['capacity_budget_usd_m'])} PV. "
             f"Committed: {fmt(data['spent'])}.\n")
    L.append("| # | Good | Instrument | Priority score | Hedge cost (PV) | Benefit/cost | Cumulative | Status |")
    L.append("|---|---|---|---|---|---|---|---|")
    for i, s in enumerate(data["schedule"], 1):
        L.append(f"| {i} | {s['name']} | {s['instrument']} | {fmt(s['priority_score'])} | "
                 f"{fmt(s['cost_pv'])} | {s['benefit_per_cost']:.2f} | {fmt(s['cumulative_cost'])} | {s['status']} |")
    L.append("")

    cc = data["crosscheck"]
    L.append("## Exposure-index cross-check (Section 4.6)\n")
    L.append(f"Top-tier agreement between the priority schedule and the exposure ranking: "
             f"{cc['agreement']*100:.0f}%.\n")
    L.append("Highest unhedged tail exposure (regardless of spend):\n")
    for i, (gid, name, val) in enumerate(cc["exposure_rank"], 1):
        L.append(f"{i}. {name} ({gid}) - {fmt(val)}")
    if cc["high_exposure_low_priority"]:
        L.append("\n**High-exposure / low-priority flags** (inspect): " +
                 ", ".join(cc["high_exposure_low_priority"]))
    else:
        L.append("\nNo high-exposure / low-priority divergences in the top tier.")
    L.append("")

    L.append("## Per-good instrument detail\n")
    for r in data["results"]:
        g = r["good"]
        L.append(f"### {g['name']} ({g['id']}) - {g['sector']}\n")
        L.append("| Instrument | NRV median | p10 | p90 |")
        L.append("|---|---|---|---|")
        for name, s in r["instruments"].items():
            mark = " (chosen)" if name == r["chosen_instrument"] else ""
            L.append(f"| {name}{mark} | {fmt(s['median'])} | {fmt(s['p10'])} | {fmt(s['p90'])} |")
        L.append("")

    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(L))


def write_csv(out, data):
    import csv
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "name", "sector", "confidence", "decision", "chosen_instrument",
                    "nrv_p10", "nrv_median", "nrv_p90", "exposure_p10", "exposure_median",
                    "exposure_p90", "priority_score", "chosen_cost_pv"])
        for r in data["results"]:
            g = r["good"]; nrv = r["nrv"]; ex = r["exposure"]
            w.writerow([g["id"], g["name"], g["sector"], g["confidence"], r["decision"],
                        r["chosen_instrument"], round(nrv["p10"], 1), round(nrv["median"], 1),
                        round(nrv["p90"], 1), round(ex["p10"], 1), round(ex["median"], 1),
                        round(ex["p90"], 1), round(r["priority_score"], 1),
                        round(r["chosen_cost_pv"], 1) if r["chosen_cost_pv"] else ""])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--draws", type=int, default=CONFIG["n_draws"])
    ap.add_argument("--seed", type=int, default=CONFIG["seed"])
    ap.add_argument("--goods", default=os.path.join(HERE, "goods_calibrated.csv"))
    ap.add_argument("--instruments", default=os.path.join(HERE, "instruments.csv"))
    args = ap.parse_args()

    cfg = dict(CONFIG); cfg["n_draws"] = args.draws; cfg["seed"] = args.seed
    import csv as _csv
    validate.check("goods", validate.validate_goods(list(_csv.DictReader(open(args.goods, encoding="utf-8")))))
    validate.check("instruments", validate.validate_instruments(list(_csv.DictReader(open(args.instruments, encoding="utf-8")))))
    goods = engine.load_goods(args.goods)
    instruments = engine.load_instruments(args.instruments)
    data = engine.run(goods, instruments, cfg)

    os.makedirs(OUT, exist_ok=True)
    md = os.path.join(OUT, "rpv_results.md")
    csvp = os.path.join(OUT, "rpv_results.csv")
    write_markdown(md, data, cfg)
    write_csv(csvp, data)

    # console digest
    print(f"RPV run | seed {cfg['seed']} | {cfg['n_draws']:,} draws | {len(goods)} goods")
    print("-" * 72)
    for r in sorted(data["results"], key=lambda r: r["priority_score"], reverse=True):
        g = r["good"]
        print(f"{g['id']:>5}  {g['name'][:34]:<34} {r['decision']:<14} "
              f"{r['chosen_instrument']:<13} NRV {fmt(r['nrv']['median'])}")
    print("-" * 72)
    print(f"Schedule funded: {fmt(data['spent'])} of {fmt(cfg['capacity_budget_usd_m'])} budget; "
          f"{sum(1 for s in data['schedule'] if s['status']=='funded')} hedges funded.")
    print(f"Exposure/priority top-tier agreement: {data['crosscheck']['agreement']*100:.0f}%")
    if data["crosscheck"]["high_exposure_low_priority"]:
        print("High-exposure/low-priority flags:", ", ".join(data["crosscheck"]["high_exposure_low_priority"]))
    print(f"\nWrote {os.path.basename(md)} and {os.path.basename(csvp)}")


if __name__ == "__main__":
    main()
