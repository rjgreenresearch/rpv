# Resilience Premium Valuation (RPV)

A companion calibration tool for *The Resilience Premium*. It implements the
decision framework of Sections 3 and 4: for each critical good it values every
instrument on the hedging menu as a band over uncertain inputs, selects the
instrument that maximizes robust net resilience value, and returns a
confidence-weighted priority schedule plus an exposure-index cross-check.

The tool's job is to turn the framework into numbers the later sections need -
the policy recommendations, the priority schedule, and the decision-support
layer all depend on its output. It is a decision framework, not an estimator:
it reports where a hedge is justified across the plausible range of inputs, not
a point-optimal plan.

## Design

- **Standard library only** - no numpy or pandas. Runs on Windows and on
  Termux/Android.
- **Seeded and reproducible** - the same seed yields identical output. Verified
  by `tests.py`.
- **Bands, not points** - every quantity is a triangular `(low, mode, high)`
  prior; every result is a median with 10th and 90th percentiles.
- **Robust sign rule** - a good is labeled HEDGE only where net resilience value
  is positive at the 10th percentile. Positive-in-expectation-but-not-robust is
  COLLECT DATA; open-trade-wins is TRADE.

## Files

| File | Role |
|---|---|
| `engine.py` | Core valuation: sampling, PV, per-good Monte Carlo, schedule, cross-check |
| `goods.csv` | Input dataset - one row per critical good, parameters as bands |
| `instruments.csv` | The hedging menu and each instrument's risk/cost transform |
| `run.py` | Loads inputs, runs the model, writes `rpv_results.md` and `rpv_results.csv` |
| `tests.py` | Reproducibility and decision-rule invariants |
| `data_schema.md` | What each input field means and how to collect it |

## Run

```
python run.py                      # default seed and 20,000 draws
python run.py --draws 50000 --seed 7
python tests.py                    # checks
```

Configuration (horizon, discount-rate band, draw count, seed, capacity budget)
is at the top of `run.py`.

## Methodology to code

- **Premium with endogenous entry (4.1)** - `premium_pct * entry_relief * import_value`;
  `entry_relief` measures the gap that survives latent entry, so the premium is the
  cost of capacity the market would not supply on its own, and is a lower bound on
  the true cost (dynamic gains from trade are not subtracted).
- **Probability as a band (4.2)** - `p_annual` is sampled, never fixed; the robust
  sign rule, not the mean, decides.
- **Time-to-recover / time-to-survive severity (4.3)** - severity per event is the
  per-year cascade cost times `max(0, ttr - tts)`.
- **Discount-rate band and declining variant (4.4)** - the rate is drawn from a
  band each draw; `declining_annuity_factor` provides the Gollier-style robustness
  variant.
- **Flexible instruments as real options (4.5)** - a flexible hedge adds the value
  of the right, not the obligation, to escalate to full reshoring when the drawn
  hazard deteriorates past its mode; valued per draw and averaged.
- **Confidence-weighted schedule (3.3)** - greedy by priority benefit per unit of
  constrained cost, under a capacity budget.
- **Exposure cross-check (4.6)** - ranks goods by unhedged tail exposure regardless
  of spend and flags high-exposure / low-priority nodes.

## What it does not do

- The instrument transforms in `instruments.csv` are **structural assumptions**,
  first-pass and meant to be tuned; they are not estimated.
- `cascade_usd_m_yr` is the **MED ultimate cost** per good and is the single most
  consequential input; the starter values are order-of-magnitude priors pending
  the MED per-good calibration.
- The option value is a transparent proxy (digital deterioration trigger,
  mid-horizon exercise), not a lattice or least-squares Monte Carlo.
- Correlated-shock scenarios are scaffolded (`correlation_group`) but not yet
  driving joint draws.
- It is an analytical aid, not investment, legal, or procurement advice.

## Starter dataset

`goods.csv` seeds the confidence-hard chokepoints from primary sources - gallium,
germanium, rare-earth separation and magnets, tungsten, natural graphite, yttrium,
and antimony (USGS Mineral Commodity Summaries 2025; several under active Chinese
export controls), and sole-source pharmaceutical APIs (FDA Drug Master File) - plus
elastic, low-cascade goods (apparel, furniture, electronics assembly) that the
boundary should, and does, send to open trade. The result reproduces the paper's
thesis from the data rather than asserting it: resilience for the critical few, the
trade dividend for the many.
