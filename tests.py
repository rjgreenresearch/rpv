"""
Tests for the RPV engine: reproducibility and decision-rule invariants.
Run:  python tests.py
"""
import os
import engine

HERE = os.path.dirname(os.path.abspath(__file__))

CFG = {
    "horizon_years": 20,
    "discount_rate": (0.02, 0.04, 0.07),
    "n_draws": 8000,
    "seed": 20260605,
    "capacity_budget_usd_m": 12000,
    "crosscheck_top_k": 8,
}


def load():
    goods = engine.load_goods(os.path.join(HERE, "goods_calibrated.csv"))
    instruments = engine.load_instruments(os.path.join(HERE, "instruments.csv"))
    return goods, instruments


def test_reproducible():
    goods, instruments = load()
    a = engine.run(goods, instruments, CFG)
    b = engine.run(goods, instruments, CFG)
    for ra, rb in zip(a["results"], b["results"]):
        assert abs(ra["nrv"]["median"] - rb["nrv"]["median"]) < 1e-9, \
            f"non-reproducible for {ra['good']['id']}"
    print("PASS reproducible: identical seed -> identical medians")


def test_open_trade_is_zero_baseline():
    goods, instruments = load()
    data = engine.run(goods, instruments, CFG)
    for r in data["results"]:
        ot = r["instruments"]["open_trade"]["median"]
        assert abs(ot) < 1e-6, f"open_trade NRV not ~0 for {r['good']['id']}: {ot}"
    print("PASS open_trade NRV is the zero baseline for every good")


def test_trade_vs_hedge_discrimination():
    goods, instruments = load()
    data = engine.run(goods, instruments, CFG)
    dec = {r["good"]["id"]: r["decision"] for r in data["results"]}
    for gid in ("APP", "FURN"):
        assert dec[gid] == "TRADE", f"{gid} should be TRADE, got {dec[gid]}"
    for gid in ("GA", "REE"):
        assert dec[gid].startswith("HEDGE"), f"{gid} should HEDGE, got {dec[gid]}"
    print("PASS boundary discriminates: elastic goods TRADE, chokepoints HEDGE")


def test_budget_respected():
    goods, instruments = load()
    data = engine.run(goods, instruments, CFG)
    funded = sum(s["cost_pv"] for s in data["schedule"] if s["status"] == "funded")
    assert funded <= CFG["capacity_budget_usd_m"] + 1e-6, "funded cost exceeds budget"
    print(f"PASS capacity constraint respected: funded {funded:.0f} <= {CFG['capacity_budget_usd_m']}")


def test_exposure_sorted():
    goods, instruments = load()
    data = engine.run(goods, instruments, CFG)
    vals = [v for _, _, v in data["crosscheck"]["exposure_rank"]]
    assert vals == sorted(vals, reverse=True), "exposure ranking not sorted"
    print("PASS exposure cross-check ranking is sorted descending")


def test_deploy_reproducible():
    import deploy
    doms = deploy.load_domains(os.path.join(HERE, "deploy_inputs.csv"))
    a = deploy.run(doms, deploy.CONFIG)
    b = deploy.run(doms, deploy.CONFIG)
    for ra, rb in zip(a, b):
        assert abs(ra["median"] - rb["median"]) < 1e-9, "deploy non-reproducible"
    print("PASS deploy reproducible: identical seed -> identical scores")


def test_deploy_healthcare_demoted():
    import deploy
    doms = deploy.load_domains(os.path.join(HERE, "deploy_inputs.csv"))
    res = {r["domain"]["id"]: r for r in deploy.run(doms, deploy.CONFIG)}
    assert res["HEALTHCARE"]["median"] < res["HOUSING"]["median"], "healthcare not below housing"
    assert res["HEALTHCARE"]["tier"] >= 2, "healthcare not demoted"
    assert res["HOUSING"]["tier"] == 1, "housing not top tier"
    print("PASS deploy demotes healthcare (low supply-responsiveness), housing top tier")


if __name__ == "__main__":
    test_reproducible()
    test_open_trade_is_zero_baseline()
    test_trade_vs_hedge_discrimination()
    test_budget_respected()
    test_exposure_sorted()
    test_deploy_reproducible()
    test_deploy_healthcare_demoted()
    print("\nAll tests passed.")
