# The Resilience Premium - Results Report

Generated 2026-06-09 10:03 UTC | resilience seed 20260605, 20,000 draws | deployment seed 20260605, 20,000 draws | horizon 20y | discount band (0.02, 0.04, 0.07)

Reproducible: identical seeds reproduce every figure below. All values are present-value bands over the input and discount-rate priors. A decision is HEDGE only where net resilience value is positive at the 10th percentile.

## Section 6 - Resilience for the critical few

Of 19 goods: 15 robust hedges, 2 collect-data, 2 take the trade dividend. Schedule commits $10.7B of a $12.0B capacity budget; exposure/priority top-tier agreement 100%.

![Resilience boundary](figures/fig1_boundary.png)

| Good | Decision | Instrument | Net resilience value (PV) |
|---|---|---|---|
| Advanced logic chips (<7nm) | HEDGE (robust) | full_reshore | $2,226.5B [$737.4B, $5,494.2B] |
| Rare-earth magnets/separation | HEDGE (robust) | full_reshore | $936.1B [$400.0B, $1,894.5B] |
| Crude oil via Strait of Hormuz | COLLECT DATA | warm_capacity | $615.3B [$-32.9B, $1,830.1B] |
| Natural graphite/anode | HEDGE (robust) | full_reshore | $308.8B [$128.9B, $658.7B] |
| Tungsten | HEDGE (robust) | full_reshore | $223.3B [$88.4B, $484.3B] |
| Gallium | HEDGE (robust) | full_reshore | $206.1B [$85.9B, $433.5B] |
| Germanium | HEDGE (robust) | full_reshore | $112.5B [$45.2B, $238.9B] |
| Beta-lactam APIs (6-APA) | HEDGE (robust) | full_reshore | $109.1B [$42.6B, $236.6B] |
| Heparin API (porcine) | HEDGE (robust) | full_reshore | $97.3B [$38.0B, $212.5B] |
| Yttrium | HEDGE (robust) | full_reshore | $95.5B [$36.6B, $208.4B] |
| Magnesium metal | HEDGE (robust) | full_reshore | $81.3B [$28.9B, $189.3B] |
| Antimony | HEDGE (robust) | full_reshore | $80.7B [$31.2B, $177.9B] |
| Lithium chemicals | HEDGE (robust) | warm_capacity | $59.3B [$20.3B, $143.5B] |
| Vancomycin API | HEDGE (robust) | full_reshore | $54.9B [$21.3B, $119.5B] |
| Acetaminophen API | HEDGE (robust) | full_reshore | $17.5B [$5.4B, $42.8B] |
| Solar PV modules | HEDGE (robust) | warm_capacity | $13.1B [$1.8B, $38.1B] |
| Consumer electronics assembly | COLLECT DATA | stockpile | $544M [$-2.7B, $5.7B] |
| Apparel and textiles | TRADE | open_trade | $0M [$0M, $0M] |
| Furniture | TRADE | open_trade | $0M [$0M, $0M] |

![Exposure vs priority cross-check](figures/fig2_crosscheck.png)

## Section 5 - Deploying the dividend

Tier 1: Housing, Childcare. Tier 2: Energy (utilities + fuel), Food, Transportation. Remaining domains fall to Tier 3.

![Deployment ranking](figures/fig3_deployment.png)

| Tier | Domain | Relative score | Allocation weight |
|---|---|---|---|
| 1 | Housing | 1.00 [1.00, 1.00] | 26% |
| 1 | Childcare | 0.89 [0.81, 0.99] | 23% |
| 2 | Energy (utilities + fuel) | 0.70 [0.64, 0.77] | 18% |
| 2 | Food | 0.68 [0.62, 0.74] | 17% |
| 2 | Transportation | 0.65 [0.59, 0.72] | 17% |
| 3 | Higher education | 0.46 [0.41, 0.52] | - |
| 3 | Healthcare | 0.46 [0.40, 0.52] | - |
| 3 | Broadband/telecom | 0.45 [0.40, 0.50] | - |

## Provenance and caveats

Cascade values are derived (downstream output-at-risk x halt fraction; see outputs/cascade_derivation.csv) from sourced bases - SIA semiconductor sales, USGS Mineral Commodity Summaries, US health-spending aggregates, and Dallas Fed / Oxford Economics oil-shock estimates for the Hormuz node. Downstream bases remain order-of-magnitude and halt fractions are judgment bands; every result is therefore a band, and only robust-sign decisions are reported as such. Detailed tables: outputs/rpv_results.md and outputs/deploy_results.md.
