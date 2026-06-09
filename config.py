"""Configuration loader. Reads config.json, falls back to documented defaults."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))

_DEFAULTS = {
    "resilience": {
        "horizon_years": 20,
        "discount_rate": [0.02, 0.04, 0.07],
        "n_draws": 20000,
        "seed": 20260605,
        "capacity_budget_usd_m": 12000,
        "crosscheck_top_k": 8,
    },
    "deployment": {
        "n_draws": 20000,
        "seed": 20260605,
        "tier1_cut": 0.80,
        "tier2_cut": 0.55,
        "notional_dividend_usd_b": 100,
    },
}


def load(section):
    cfg = dict(_DEFAULTS[section])
    path = os.path.join(HERE, "config.json")
    if os.path.exists(path):
        try:
            with open(path, encoding="utf-8") as f:
                cfg.update(json.load(f).get(section, {}))
        except (ValueError, OSError) as e:
            print(f"  warning: could not read config.json ({e}); using defaults")
    if isinstance(cfg.get("discount_rate"), list):
        cfg["discount_rate"] = tuple(cfg["discount_rate"])
    return cfg
