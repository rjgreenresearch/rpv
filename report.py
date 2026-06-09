"""
RPV report pipeline - one command runs everything.

    python report.py

Steps: derive cascade -> validate inputs -> run resilience valuation -> run
deployment scorer -> render figures -> write a combined REPORT.md. All generated
artifacts land in outputs/. Reproducible: fixed seeds in config.json.
"""
import os
from datetime import datetime, timezone

import config
import validate
import engine
import deploy
import derive_cascade
import run as resilience_run
import figures

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "outputs")
FIGDIR = os.path.join(OUT, "figures")


def fmt(x):
    return f"${x/1000:,.1f}B" if abs(x) >= 1000 else f"${x:,.0f}M"


def main():
    os.makedirs(OUT, exist_ok=True)
    print("RPV report pipeline")
    print("=" * 64)

    print("[1/6] deriving cascade from sourced inputs ...")
    derive_cascade.main()

    print("[2/6] validating inputs ...")
    goods = engine.load_goods(os.path.join(HERE, "goods_calibrated.csv"))
    instruments = engine.load_instruments(os.path.join(HERE, "instruments.csv"))
    domains = deploy.load_domains(os.path.join(HERE, "deploy_inputs.csv"))
    import csv as _csv
    raw_goods = list(_csv.DictReader(open(os.path.join(HERE, "goods_calibrated.csv"), encoding="utf-8")))
    raw_inst = list(_csv.DictReader(open(os.path.join(HERE, "instruments.csv"), encoding="utf-8")))
    raw_dom = list(_csv.DictReader(open(os.path.join(HERE, "deploy_inputs.csv"), encoding="utf-8")))
    validate.check("goods", validate.validate_goods(raw_goods))
    validate.check("instruments", validate.validate_instruments(raw_inst))
    validate.check("domains", validate.validate_domains(raw_dom))

    print("[3/6] running resilience valuation ...")
    rcfg = config.load("resilience")
    data = engine.run(goods, instruments, rcfg)
    resilience_run.write_markdown(os.path.join(OUT, "rpv_results.md"), data, rcfg)
    resilience_run.write_csv(os.path.join(OUT, "rpv_results.csv"), data)

    print("[4/6] running deployment scorer ...")
    dcfg = config.load("deployment")
    dres = deploy.run(domains, dcfg)
    deploy.write_report(os.path.join(OUT, "deploy_results.md"), dres, dcfg)

    print("[5/6] rendering figures ...")
    figures.generate_all(data, dres, dcfg, FIGDIR)

    print("[6/6] writing combined REPORT.md ...")
    write_combined(os.path.join(OUT, "REPORT.md"), data, dres, rcfg, dcfg)

    print("=" * 64)
    print(f"Done. See {os.path.relpath(OUT, HERE)}/REPORT.md")


def write_combined(path, data, dres, rcfg, dcfg):
    L = ["# The Resilience Premium - Results Report\n"]
    L.append(f"Generated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} | "
             f"resilience seed {rcfg['seed']}, {rcfg['n_draws']:,} draws | "
             f"deployment seed {dcfg['seed']}, {dcfg['n_draws']:,} draws | "
             f"horizon {rcfg['horizon_years']}y | discount band {tuple(rcfg['discount_rate'])}\n")
    L.append("Reproducible: identical seeds reproduce every figure below. All values are "
             "present-value bands over the input and discount-rate priors. A decision is "
             "HEDGE only where net resilience value is positive at the 10th percentile.\n")

    hedge = [r for r in data["results"] if r["decision"].startswith("HEDGE")]
    collect = [r for r in data["results"] if r["decision"] == "COLLECT DATA"]
    trade = [r for r in data["results"] if r["decision"] == "TRADE"]
    L.append("## Section 6 - Resilience for the critical few\n")
    L.append(f"Of {len(data['results'])} goods: {len(hedge)} robust hedges, "
             f"{len(collect)} collect-data, {len(trade)} take the trade dividend. "
             f"Schedule commits {fmt(data['spent'])} of a {fmt(rcfg['capacity_budget_usd_m'])} "
             f"capacity budget; exposure/priority top-tier agreement "
             f"{data['crosscheck']['agreement']*100:.0f}%.\n")
    L.append("![Resilience boundary](figures/fig1_boundary.png)\n")
    L.append("| Good | Decision | Instrument | Net resilience value (PV) |")
    L.append("|---|---|---|---|")
    for r in sorted(data["results"], key=lambda r: r["nrv"]["median"], reverse=True):
        n = r["nrv"]
        L.append(f"| {r['good']['name']} | {r['decision']} | {r['chosen_instrument']} | "
                 f"{fmt(n['median'])} [{fmt(n['p10'])}, {fmt(n['p90'])}] |")
    L.append("\n![Exposure vs priority cross-check](figures/fig2_crosscheck.png)\n")

    L.append("## Section 5 - Deploying the dividend\n")
    t1 = [r["domain"]["name"] for r in dres if r["tier"] == 1]
    t2 = [r["domain"]["name"] for r in dres if r["tier"] == 2]
    L.append(f"Tier 1: {', '.join(t1)}. Tier 2: {', '.join(t2)}. "
             "Remaining domains fall to Tier 3.\n")
    L.append("![Deployment ranking](figures/fig3_deployment.png)\n")
    L.append("| Tier | Domain | Relative score | Allocation weight |")
    L.append("|---|---|---|---|")
    for r in dres:
        w = f"{r['weight']*100:.0f}%" if r["weight"] > 0 else "-"
        L.append(f"| {r['tier']} | {r['domain']['name']} | "
                 f"{r['median']:.2f} [{r['p10']:.2f}, {r['p90']:.2f}] | {w} |")

    L.append("\n## Provenance and caveats\n")
    L.append("Cascade values are derived (downstream output-at-risk x halt fraction; see "
             "outputs/cascade_derivation.csv) from sourced bases - SIA semiconductor sales, "
             "USGS Mineral Commodity Summaries, US health-spending aggregates, and Dallas "
             "Fed / Oxford Economics oil-shock estimates for the Hormuz node. Downstream "
             "bases remain order-of-magnitude and halt fractions are judgment bands; every "
             "result is therefore a band, and only robust-sign decisions are reported as "
             "such. Detailed tables: outputs/rpv_results.md and outputs/deploy_results.md.\n")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(L))


if __name__ == "__main__":
    main()
