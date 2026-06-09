# Resilience Premium Valuation (RPV)

A decision-support engine for *The Resilience Premium* (MTS research program). RPV
turns the paper's framework into reproducible numbers: for each critical good it
values every hedging instrument as a band over uncertain inputs, selects the
instrument that maximizes **robust** net resilience value, and returns a
confidence-weighted priority schedule with an exposure-index cross-check
(Sections 3, 4, and 6). A companion scorer ranks where the trade dividend should
be deployed as supply-side capacity (Section 5).

It is a decision framework, not an estimator. It reports where a hedge is
justified across the plausible range of inputs, not a point-optimal plan, and it
reports a figure only where the figure's sign survives the input bands.

---

## Design principles

- **Standard library only** for the core. The engine, scorer, cascade derivation,
  reports, validation, and tests use nothing outside the Python standard library
  (3.8+) and run unchanged on Windows and Termux/Android. `matplotlib` is the one
  optional dependency, used solely to render figures.
- **Seeded and reproducible.** Fixed seeds in `config.json` reproduce every number
  and figure exactly; `tests.py` checks this.
- **Bands, not points.** Each input is a triangular `(low, mode, high)` prior; each
  result is a median with 10th/90th percentiles.
- **Robust-sign reporting.** A good is HEDGE only where net resilience value is
  positive at the 10th percentile; positive-but-not-robust is COLLECT DATA;
  open-trade-wins is TRADE.
- **Provenance over assertion.** The most consequential input - the cascade cost -
  is derived from sourced downstream output-at-risk, not hand-set, with an audit
  trail.

---

## Repository layout

| File | Role |
|---|---|
| `engine.py` | Core resilience valuation: sampling, present value, per-good Monte Carlo, schedule, cross-check (stdlib) |
| `deploy.py` | Section 5 deployment scorer: four-axis banded scoring, tiers, allocation weights (stdlib) |
| `derive_cascade.py` | Cascade hardening: output-at-risk x halt fraction -> `goods_calibrated.csv` (stdlib) |
| `validate.py` | Input validation: structure, ranges, band ordering (stdlib) |
| `config.py` / `config.json` | Centralized configuration with documented defaults |
| `report.py` | One-command pipeline: derive -> validate -> run -> score -> figures -> combined report |
| `figures.py` | Publication figures (optional `matplotlib`) |
| `run.py` | Standalone resilience run |
| `tests.py` | Reproducibility and decision-rule invariants |
| `goods.csv` | Master input dataset - one row per critical good, parameters as bands |
| `cascade_inputs.csv` | Downstream output-at-risk and halt fraction per good, with sourced basis |
| `instruments.csv` | The hedging menu and each instrument's risk/cost transform |
| `deploy_inputs.csv` | Section 5 deployment domains scored on four axes, banded and sourced |
| `goods_calibrated.csv` | Generated: `goods.csv` with cascade columns replaced by the derivation |
| `data_schema.md` | Data dictionary and collection protocol |
| `outputs/` | Generated reports, `cascade_derivation.csv`, and `figures/` |

---

## Installation

No installation is required to reproduce the numbers:

```
python report.py
```

To render the figures, install the one optional dependency:

```
pip install -r requirements.txt
```

---

## Quick start

```
python report.py        # full pipeline -> outputs/REPORT.md (+ figures, tables)
python run.py           # resilience valuation only -> outputs/rpv_results.md
python deploy.py        # Section 5 deployment ranking -> outputs/deploy_results.md
python derive_cascade.py# rebuild goods_calibrated.csv from cascade_inputs.csv
python tests.py         # reproducibility and invariant checks
```

`run.py` accepts `--draws` and `--seed`; all other settings live in `config.json`.

---

## Methodology to code

**Resilience valuation (Sections 3-4).**

- *Premium with endogenous entry (4.1)* - `premium_pct * entry_relief * import_value`;
  `entry_relief` is the fraction of the cost gap that survives latent entry, so the
  premium is the cost of capacity the market would not supply on its own, and is a
  lower bound on the true cost (dynamic gains from trade are not subtracted).
- *Probability as a band (4.2)* - `p_annual` is sampled, never fixed; the robust-sign
  rule, not the mean, decides.
- *Time-to-recover / time-to-survive severity (4.3)* - severity per event is the
  per-year cascade cost times `max(0, ttr - tts)`.
- *Discount-rate band and declining variant (4.4)* - the rate is drawn from a band each
  draw; `declining_annuity_factor` provides the Gollier-style robustness variant.
- *Flexible instruments as real options (4.5)* - a flexible hedge adds the value of the
  right, not the obligation, to escalate to full reshoring when the drawn hazard
  deteriorates past its mode.
- *Confidence-weighted schedule (3.3)* - greedy by priority benefit per unit of
  constrained cost, under a capacity budget.
- *Exposure cross-check (4.6)* - ranks goods by unhedged tail exposure regardless of
  spend and flags high-exposure / low-priority nodes.

**Cascade hardening.** `derive_cascade.py` computes `cascade_usd_m_yr` as downstream
output-at-risk times a halt fraction (`cascade_inputs.csv`), mirroring the MED
principle that the cost is the cascade through dependent production. The arithmetic
is written to `outputs/cascade_derivation.csv`.

**Deployment scorer (Section 5).** Four axes - budget share, supply-responsiveness,
incidence, and dependency-safety (one minus dependency-risk). In each draw every axis
is normalized to the strongest domain, combined by geometric mean so no axis dominates
by its raw units, and renormalized to the top domain. Domains are grouped into tiers,
flagged borderline where a band straddles a boundary, and assigned a share of a notional
dividend in proportion to score.

---

## Reproducibility

Seeds and parameters are in `config.json` (resilience and deployment sections). The
canonical run uses seed `20260605` and 20,000 draws. Results are stable across draw
counts; `tests.py` asserts that identical seeds reproduce identical medians for both
engines.

---

## Data and provenance

Inputs are bands with a `basis`/`source` note on each row. Starter values draw on:
the SIA 2025 State of the U.S. Semiconductor Industry; USGS Mineral Commodity
Summaries 2025 (concentration and export-control status for gallium, germanium,
rare earths, tungsten, graphite, yttrium, antimony); the FDA Drug Master File for
sole-source APIs; U.S. health-spending and BLS Consumer Expenditure Survey
aggregates; and Dallas Fed, ACoM, and Oxford Economics oil-shock estimates for the
Strait of Hormuz energy node. Downstream bases remain order-of-magnitude and halt
fractions are judgment bands; treat every figure as a band, and verify external
citations before publication. See `data_schema.md` for the collection protocol.

---

## Figures

`report.py` renders three figures to `outputs/figures/`:

- `fig1_boundary.png` - net resilience value by good (PV bands): the boundary.
- `fig2_crosscheck.png` - unhedged exposure vs priority: the Section 4.6 cross-check.
- `fig3_deployment.png` - the Section 5 deployment ranking by tier.

---

## Testing

```
python tests.py
```

Checks: identical seeds reproduce identical medians (both engines); open trade is the
zero baseline for every good; the boundary discriminates (elastic goods TRADE,
chokepoints HEDGE); the capacity constraint is respected; the cross-check ranking is
sorted; and the deployment scorer demotes healthcare while placing housing in the top
tier.

---

## Limitations

- The instrument transforms in `instruments.csv` are structural assumptions, first-pass
  and meant to be tuned, not estimated.
- The cascade derivation rests on order-of-magnitude downstream bases and judgment halt
  fractions; both are deliberately wide.
- The option value is a transparent proxy (digital deterioration trigger, mid-horizon
  exercise), not a lattice or least-squares Monte Carlo.
- Correlated-shock scenarios are scaffolded (`correlation_group`) but not yet driving
  joint draws.
- This is an analytical aid, not investment, legal, or procurement advice.

---

## Citation

Green, R. J. (2026). *The Resilience Premium* (MTS research program working paper) and
the Resilience Premium Valuation tool. SSRN author 10825096; ORCID 0009-0002-9097-1021.

## License

Apache License 2.0. See `LICENSE`.
