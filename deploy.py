"""
Deployment scorer for "The Resilience Premium," Section 5.

The trade dividend preserved by taking open trade on the elastic many (the TRADE
goods in the resilience run) is a resource. This tool ranks where deploying it as
supply-side capacity raises real purchasing power the most without recreating
strategic dependency. It is the deployment side of the same boundary: resilience
for the critical few, dividend for the many, deployed where it does the most good.

Four axes, each a band:
  - budget_share          how large the domain looms in a lower-income budget
  - supply_responsiveness how much price/access improves per unit of capacity added
  - incidence             how concentrated the benefit is on wage-earner households
  - dependency_risk       risk that building capacity here deepens import dependence
                          (entered as risk; scored as safety = 1 - risk)

Method: in each Monte Carlo draw, every axis is normalized to the strongest domain
on that axis, the four normalized axes are combined by geometric mean (so no single
axis dominates by its raw units), and the result is normalized to the top domain in
that draw. This yields a relative score band per domain. Domains are then grouped
into tiers - not point ranks - and flagged borderline where the band straddles a
tier boundary. Standard library only; seeded and reproducible.
"""

import argparse
import csv
import os
from datetime import datetime, timezone

import config
import engine  # reuse tri(), band()
import validate

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "outputs")

CONFIG = config.load("deployment")

AXES = ["budget_share", "supply_responsiveness", "incidence", "dependency_risk"]


def load_domains(path):
    out = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if not row.get("id") or row["id"].strip().startswith("#"):
                continue
            d = {"id": row["id"].strip(), "name": row["name"].strip(),
                 "basis": row.get("basis", "").strip()}
            for a in AXES:
                d[a] = (float(row[a + "_low"]), float(row[a + "_mode"]), float(row[a + "_high"]))
            out.append(d)
    return out


def run(domains, cfg):
    rng = __import__("random").Random(cfg["seed"])
    n = cfg["n_draws"]
    ids = [d["id"] for d in domains]
    scores = {i: [] for i in ids}

    for _ in range(n):
        # draw axes; dependency entered as risk, scored as safety
        drawn = {}
        for d in domains:
            bs = engine.tri(rng, *d["budget_share"])
            sr = engine.tri(rng, *d["supply_responsiveness"])
            inc = engine.tri(rng, *d["incidence"])
            saf = 1.0 - engine.tri(rng, *d["dependency_risk"])
            drawn[d["id"]] = [bs, sr, inc, saf]
        # per-axis cross-domain max for normalization
        maxes = [max(drawn[i][k] for i in ids) or 1e-9 for k in range(4)]
        geo = {}
        for i in ids:
            norm = [max(drawn[i][k] / maxes[k], 1e-9) if maxes[k] > 0 else 1e-9 for k in range(4)]
            prod = 1.0
            for v in norm:
                prod *= v
            geo[i] = prod ** 0.25
        gmax = max(geo.values()) or 1e-9
        for i in ids:
            scores[i].append(geo[i] / gmax)

    results = []
    for d in domains:
        p10, med, p90 = engine.band(scores[d["id"]])
        results.append({"domain": d, "p10": p10, "median": med, "p90": p90})
    results.sort(key=lambda r: r["median"], reverse=True)

    t1, t2 = cfg["tier1_cut"], cfg["tier2_cut"]
    for r in results:
        m = r["median"]
        r["tier"] = 1 if m >= t1 else (2 if m >= t2 else 3)
        r["borderline"] = (r["p10"] < t1 <= r["p90"]) or (r["p10"] < t2 <= r["p90"])

    fundable = [r for r in results if r["tier"] <= 2]
    tot = sum(r["median"] for r in fundable) or 1.0
    for r in results:
        r["weight"] = (r["median"] / tot) if r["tier"] <= 2 else 0.0

    return results


def write_report(out, results, cfg):
    div = cfg["notional_dividend_usd_b"]
    L = ["# Resilience Premium - Deployment Ranking (Section 5)\n"]
    L.append(f"Generated {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} | "
             f"seed {cfg['seed']} | {cfg['n_draws']:,} draws\n")
    L.append("Relative scores are bands (median [p10, p90]); the top domain in each draw "
             "is 1.0. Tiers group domains rather than ranking them by point; a borderline "
             "flag means the band straddles a tier boundary. Allocation weight is the share "
             "of a deployed dividend a domain would receive if funds were split across the "
             "fundable tiers in proportion to score.\n")
    L.append("| Tier | Domain | Relative score | Allocation weight | Borderline |")
    L.append("|---|---|---|---|---|")
    for r in results:
        d = r["domain"]
        w = f"{r['weight']*100:.0f}%" if r["weight"] > 0 else "-"
        b = "yes" if r["borderline"] else ""
        L.append(f"| {r['tier']} | {d['name']} | {r['median']:.2f} [{r['p10']:.2f}, {r['p90']:.2f}] | {w} | {b} |")
    L.append("")
    L.append(f"## Illustrative allocation of a ${div}B dividend\n")
    for r in results:
        if r["weight"] > 0:
            L.append(f"- {r['domain']['name']}: ${r['weight']*div:.0f}B")
    L.append("\n## Axis basis\n")
    for r in results:
        L.append(f"- **{r['domain']['name']}** - {r['domain']['basis']}")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(L))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--draws", type=int, default=CONFIG["n_draws"])
    ap.add_argument("--seed", type=int, default=CONFIG["seed"])
    args = ap.parse_args()
    cfg = dict(CONFIG); cfg["n_draws"] = args.draws; cfg["seed"] = args.seed

    dpath = os.path.join(HERE, "deploy_inputs.csv")
    import csv as _csv
    validate.check("domains", validate.validate_domains(list(_csv.DictReader(open(dpath, encoding="utf-8")))))
    domains = load_domains(dpath)
    results = run(domains, cfg)
    os.makedirs(OUT, exist_ok=True)
    out = os.path.join(OUT, "deploy_results.md")
    write_report(out, results, cfg)

    print(f"Deployment ranking | seed {cfg['seed']} | {cfg['n_draws']:,} draws")
    print("-" * 64)
    for r in results:
        d = r["domain"]
        flag = " (borderline)" if r["borderline"] else ""
        w = f"{r['weight']*100:4.0f}%" if r["weight"] > 0 else "   -"
        print(f"  T{r['tier']}  {d['name'][:28]:<28} {r['median']:.2f}  {w}{flag}")
    print("-" * 64)
    print(f"Wrote {os.path.basename(out)}")


if __name__ == "__main__":
    main()
