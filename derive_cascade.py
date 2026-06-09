"""
Cascade hardening (MED-consistent derivation).

Replaces the hand-set cascade priors in goods.csv with values DERIVED from
citable downstream output-at-risk and a documented halt fraction:

    cascade_usd_m_yr = downstream_output_at_risk  x  halt_fraction

This mirrors the MED principle that the ultimate cost of losing an input is the
cascade through dependent production, not the input's replacement price. Both
factors are bands; the derivation propagates the band endpoint-wise (low x low,
mode x mode, high x high), which is deliberately wide.

Reads:  goods.csv, cascade_inputs.csv
Writes: goods_calibrated.csv  (identical to goods.csv except cascade columns)
        cascade_derivation.csv (audit trail of the arithmetic)
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "outputs")


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    goods = read_csv(os.path.join(HERE, "goods.csv"))
    cin = {r["id"]: r for r in read_csv(os.path.join(HERE, "cascade_inputs.csv"))}

    # repair any source fields that contained unquoted commas (DictReader puts
    # the overflow under the None key); rejoin so the output is clean and quoted
    for g in goods:
        if None in g:
            extra = g.pop(None)
            g["source"] = (",".join([g.get("source", "")] + list(extra))).strip(",")

    fieldnames = [k for k in goods[0].keys() if k is not None]
    audit = [["id", "base_low", "base_mode", "base_high",
              "halt_low", "halt_mode", "halt_high",
              "cascade_low", "cascade_mode", "cascade_high", "basis"]]

    for g in goods:
        c = cin.get(g["id"])
        if not c:
            print(f"  WARNING: no cascade input for {g['id']}, leaving as-is")
            continue
        trip = []
        for lvl in ("low", "mode", "high"):
            base = float(c[f"downstream_base_usd_m_{lvl}"])
            halt = float(c[f"halt_fraction_{lvl}"])
            casc = round(base * halt, 0)
            trip.append(casc)
            g[f"cascade_usd_m_yr_{lvl}"] = str(int(casc))
        audit.append([g["id"],
                      c["downstream_base_usd_m_low"], c["downstream_base_usd_m_mode"], c["downstream_base_usd_m_high"],
                      c["halt_fraction_low"], c["halt_fraction_mode"], c["halt_fraction_high"],
                      int(trip[0]), int(trip[1]), int(trip[2]), c["basis"]])

    with open(os.path.join(HERE, "goods_calibrated.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(goods)

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "cascade_derivation.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(audit)

    print("Derived cascade (MED-consistent: output-at-risk x halt fraction), $M/yr:")
    print(f"{'id':>6}  {'base mode':>12}  {'halt mode':>9}  {'cascade low':>12}  {'cascade mode':>12}  {'cascade high':>12}")
    for row in audit[1:]:
        print(f"{row[0]:>6}  {int(row[2]):>12,}  {float(row[5]):>9.2f}  "
              f"{row[7]:>12,}  {row[8]:>12,}  {row[9]:>12,}")
    print("\nWrote goods_calibrated.csv and cascade_derivation.csv")


if __name__ == "__main__":
    main()
