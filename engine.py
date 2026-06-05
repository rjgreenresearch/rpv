"""
Resilience Premium Valuation (RPV) engine.

Implements the decision framework of "The Resilience Premium" (Sections 3-4):
per critical good, value each instrument on the menu as a band over uncertain
inputs, select the instrument that maximizes robust net resilience value, and
return a confidence-weighted priority schedule plus an exposure-index cross-check.

Design discipline (matches the MTS program tooling convention):
  - standard library only (no numpy/pandas); runs on Windows and Termux/Android
  - seeded and reproducible; identical seed -> identical output
  - every quantity reported as a band (median with 10th/90th percentiles)
  - no point estimates are treated as truth; decisions are reported only where
    their sign is robust across the input bands and the discount-rate band

Inputs are triangular(low, mode, high) priors. Triangular is used because the
calibration (Section 4) supplies a plausible low, a best estimate, and a
plausible high for each quantity rather than a fitted distribution.
"""

import csv
import math
import random

# ----------------------------------------------------------------------------
# Band sampling and present-value helpers
# ----------------------------------------------------------------------------

def tri(rng, low, mode, high):
    """Draw from a triangular band. Degenerate bands return the point."""
    low = float(low); mode = float(mode); high = float(high)
    if high <= low:
        return low
    if mode < low:
        mode = low
    if mode > high:
        mode = high
    return rng.triangular(low, high, mode)


def annuity_factor(years, r):
    """PV of $1 received at the end of each year for `years` years at rate r."""
    if r <= -0.999:
        r = -0.999
    if abs(r) < 1e-9:
        return float(years)
    return (1.0 - (1.0 + r) ** (-years)) / r


def declining_annuity_factor(years, r_short, r_long, tau=15.0):
    """PV of a unit annual stream under a declining discount rate (Gollier-style).

    The instantaneous rate falls from r_short toward r_long with timescale tau.
    Used as a robustness variant for long-horizon catastrophe discounting.
    """
    total = 0.0
    cumulative = 1.0
    for t in range(1, int(years) + 1):
        r_t = r_long + (r_short - r_long) * math.exp(-(t - 1) / tau)
        cumulative *= (1.0 + r_t)
        total += 1.0 / cumulative
    return total


def percentile(sorted_vals, q):
    """Linear-interpolation percentile q in [0,1] over a pre-sorted list."""
    if not sorted_vals:
        return 0.0
    if len(sorted_vals) == 1:
        return sorted_vals[0]
    idx = q * (len(sorted_vals) - 1)
    lo = int(math.floor(idx)); hi = int(math.ceil(idx))
    if lo == hi:
        return sorted_vals[lo]
    frac = idx - lo
    return sorted_vals[lo] * (1 - frac) + sorted_vals[hi] * frac


def band(vals):
    """Return (p10, median, p90) for a list of draws."""
    s = sorted(vals)
    return percentile(s, 0.10), percentile(s, 0.50), percentile(s, 0.90)


# ----------------------------------------------------------------------------
# Data loading
# ----------------------------------------------------------------------------

CONFIDENCE_WEIGHT = {"hard": 1.0, "medium": 0.6, "soft": 0.3}

GOOD_BANDS = [
    "import_value_usd_m", "premium_pct", "entry_relief", "p_annual",
    "cascade_usd_m_yr", "ttr_years", "tts_years",
]


def load_goods(path):
    goods = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if not row.get("id") or row["id"].strip().startswith("#"):
                continue
            g = {
                "id": row["id"].strip(),
                "name": row["name"].strip(),
                "sector": row.get("sector", "").strip(),
                "confidence": row.get("confidence", "soft").strip().lower(),
                "correlation_group": row.get("correlation_group", "").strip(),
                "source": row.get("source", "").strip(),
            }
            for b in GOOD_BANDS:
                g[b] = (float(row[b + "_low"]), float(row[b + "_mode"]), float(row[b + "_high"]))
            goods.append(g)
    return goods


def load_instruments(path):
    instruments = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if not row.get("name") or row["name"].strip().startswith("#"):
                continue
            instruments.append({
                "name": row["name"].strip(),
                "p_mult": float(row["p_mult"]),
                "s_mult": float(row["s_mult"]),
                "ttr_mult": float(row["ttr_mult"]),
                "tts_add_years": float(row["tts_add_years"]),
                "premium_mult": float(row["premium_mult"]),
                "flexible": str(row["flexible"]).strip().lower() in ("1", "true", "yes"),
                "exercise_cost_mult": float(row["exercise_cost_mult"]),
            })
    return instruments


# ----------------------------------------------------------------------------
# Core valuation
# ----------------------------------------------------------------------------

def _expected_annual_loss(p_annual, cascade_yr, exposure_window, s_mult):
    """Expected annual loss = annual disruption hazard x severity per event.

    Severity per event integrates the per-year cascade cost over the exposure
    window (time-to-recover net of time-to-survive), per Section 4.3.
    """
    severity_per_event = cascade_yr * s_mult * exposure_window
    return p_annual * severity_per_event, severity_per_event


def evaluate_good(good, instruments, cfg, rng):
    """Monte Carlo valuation of every instrument for one good.

    Returns per-instrument NRV bands, the boundary choice (argmax robust NRV),
    a decision label, and the unhedged tail exposure used for the cross-check.
    """
    n = cfg["n_draws"]
    T = cfg["horizon_years"]
    r_lo, r_mode, r_hi = cfg["discount_rate"]

    inst_draws = {h["name"]: [] for h in instruments}
    exposure_draws = []  # unhedged tail exposure (open trade), regardless of spend

    # locate full_reshore and open_trade for the option / baseline
    reshore = next((h for h in instruments if h["name"] == "full_reshore"), None)
    open_trade = next((h for h in instruments if h["name"] == "open_trade"), instruments[0])

    for _ in range(n):
        iv = tri(rng, *good["import_value_usd_m"])
        prem_pct = tri(rng, *good["premium_pct"])
        relief = tri(rng, *good["entry_relief"])
        p0 = tri(rng, *good["p_annual"])
        casc = tri(rng, *good["cascade_usd_m_yr"])
        ttr0 = tri(rng, *good["ttr_years"])
        tts0 = tri(rng, *good["tts_years"])
        r = tri(rng, r_lo, r_mode, r_hi)
        af = annuity_factor(T, r)

        # full premium (per year) net of endogenous-entry relief, Section 4.1
        full_annual_premium = prem_pct * relief * iv

        # baseline (open trade) expected annual loss
        ew0 = max(0.0, ttr0 - tts0)
        loss0, _ = _expected_annual_loss(p0 * open_trade["p_mult"], casc, ew0, open_trade["s_mult"])
        exposure_draws.append(loss0 * af)  # PV of unhedged tail exposure

        for h in instruments:
            p_h = p0 * h["p_mult"]
            ttr_h = ttr0 * h["ttr_mult"]
            tts_h = tts0 + h["tts_add_years"]
            ew_h = max(0.0, ttr_h - tts_h)
            loss_h, sev_h = _expected_annual_loss(p_h, casc, ew_h, h["s_mult"])

            avoided = (loss0 - loss_h) * af              # PV avoided tail loss vs open trade
            cost = full_annual_premium * h["premium_mult"] * af  # PV premium stream
            nrv = avoided - cost

            # real-option value of a flexible hedge (Section 4.5):
            # the right, not obligation, to escalate to full reshore if the
            # disruption signal deteriorates (drawn hazard above its mode).
            if h["flexible"] and reshore is not None:
                deteriorated = p0 > good["p_annual"][1]  # signal worse than expected
                if deteriorated:
                    p_re = p0 * reshore["p_mult"]
                    ttr_re = ttr0 * reshore["ttr_mult"]
                    ew_re = max(0.0, ttr_re - (tts0 + reshore["tts_add_years"]))
                    loss_re, _ = _expected_annual_loss(p_re, casc, ew_re, reshore["s_mult"])
                    escalation_benefit = (loss_h - loss_re) * af
                    extra_premium = full_annual_premium * (reshore["premium_mult"] - h["premium_mult"])
                    exercise_cost = max(0.0, extra_premium) * h["exercise_cost_mult"] * af
                    # exercise occurs mid-horizon on average -> ~0.5 of remaining value
                    option_value = max(0.0, (escalation_benefit - exercise_cost) * 0.5)
                    nrv += option_value

            inst_draws[h["name"]].append(nrv)

    # summarize each instrument
    inst_summary = {}
    for name, vals in inst_draws.items():
        p10, med, p90 = band(vals)
        inst_summary[name] = {"p10": p10, "median": med, "p90": p90}

    # boundary: instrument with the highest median NRV
    best_name = max(inst_summary, key=lambda k: inst_summary[k]["median"])
    best = inst_summary[best_name]

    # decision rule (Section 4.7): robust only where sign holds at p10
    if best["median"] <= 0:
        decision = "TRADE"          # open trade wins; take the dividend
        chosen = "open_trade"
    elif best["p10"] > 0:
        decision = "HEDGE (robust)"
        chosen = best_name
    else:
        decision = "COLLECT DATA"   # positive in expectation, not robust
        chosen = best_name

    exp_p10, exp_med, exp_p90 = band(exposure_draws)
    conf_w = CONFIDENCE_WEIGHT.get(good["confidence"], 0.3)

    # priority benefit: robust NRV of the chosen hedge, confidence-weighted
    robust_nrv = best["p10"] if decision == "HEDGE (robust)" else max(0.0, best["median"])
    chosen_cost = None
    if chosen != "open_trade":
        # PV premium of chosen instrument at the median draw (for the budget constraint)
        iv_m = good["import_value_usd_m"][1]
        prem_m = good["premium_pct"][1] * good["entry_relief"][1] * iv_m
        h = next(x for x in instruments if x["name"] == chosen)
        chosen_cost = prem_m * h["premium_mult"] * annuity_factor(T, r_mode)

    return {
        "good": good,
        "instruments": inst_summary,
        "boundary_instrument": best_name,
        "chosen_instrument": chosen,
        "decision": decision,
        "nrv": best,
        "exposure": {"p10": exp_p10, "median": exp_med, "p90": exp_p90},
        "confidence_weight": conf_w,
        "priority_score": robust_nrv * conf_w,
        "chosen_cost_pv": chosen_cost,
    }


# ----------------------------------------------------------------------------
# Portfolio: confidence-weighted schedule and exposure cross-check
# ----------------------------------------------------------------------------

def build_schedule(results, capacity_budget_usd_m):
    """Greedy priority schedule under a capacity (capital) constraint, Section 3.3.

    Goods are ordered by priority benefit per unit of constrained cost; the
    schedule fills until the budget is exhausted. Goods whose decision is TRADE
    are excluded (no hedge purchased).
    """
    candidates = [r for r in results if r["chosen_instrument"] != "open_trade"
                  and r["priority_score"] > 0 and r["chosen_cost_pv"]]
    for r in candidates:
        r["benefit_per_cost"] = r["priority_score"] / max(r["chosen_cost_pv"], 1e-6)
    candidates.sort(key=lambda r: r["benefit_per_cost"], reverse=True)

    schedule = []
    spent = 0.0
    for r in candidates:
        within = (capacity_budget_usd_m is None) or (spent + r["chosen_cost_pv"] <= capacity_budget_usd_m)
        status = "funded" if within else "deferred"
        if within:
            spent += r["chosen_cost_pv"]
        schedule.append({
            "id": r["good"]["id"], "name": r["good"]["name"],
            "instrument": r["chosen_instrument"], "decision": r["decision"],
            "priority_score": r["priority_score"], "cost_pv": r["chosen_cost_pv"],
            "benefit_per_cost": r["benefit_per_cost"], "cumulative_cost": spent,
            "status": status, "confidence": r["good"]["confidence"],
        })
    return schedule, spent


def exposure_crosscheck(results, top_k=8):
    """Cross-check the schedule against an exposure-index ranking, Section 4.6.

    Ranks goods by unhedged tail exposure (regardless of spend) and compares the
    top tier with the priority ranking, flagging low-spend / high-exposure nodes.
    """
    by_exposure = sorted(results, key=lambda r: r["exposure"]["median"], reverse=True)
    by_priority = sorted(results, key=lambda r: r["priority_score"], reverse=True)
    exp_top = [r["good"]["id"] for r in by_exposure[:top_k]]
    pri_top = [r["good"]["id"] for r in by_priority[:top_k]]
    overlap = [i for i in exp_top if i in pri_top]
    only_exposure = [i for i in exp_top if i not in pri_top]  # high exposure, low priority
    return {
        "exposure_rank": [(r["good"]["id"], r["good"]["name"], r["exposure"]["median"]) for r in by_exposure[:top_k]],
        "priority_rank": [(r["good"]["id"], r["good"]["name"], r["priority_score"]) for r in by_priority[:top_k]],
        "overlap": overlap,
        "high_exposure_low_priority": only_exposure,
        "agreement": len(overlap) / max(1, len(exp_top)),
    }


def run(goods, instruments, cfg):
    rng = random.Random(cfg["seed"])
    results = [evaluate_good(g, instruments, cfg, rng) for g in goods]
    schedule, spent = build_schedule(results, cfg.get("capacity_budget_usd_m"))
    crosscheck = exposure_crosscheck(results, cfg.get("crosscheck_top_k", 8))
    return {"results": results, "schedule": schedule, "spent": spent, "crosscheck": crosscheck}
