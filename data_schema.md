# RPV input data schema and collection protocol

Every critical good is described by seven uncertain quantities, each supplied as a
triangular band: a plausible low, a best estimate (mode), and a plausible high.
The tool reasons over the bands; it never asks for a single number it would then
treat as truth. Collect what is known, set the band wide where it is not, and tag
the good's overall data confidence. The decision rule will return COLLECT DATA
wherever a band is too wide to yield a robust sign, which is the intended behavior.

## Fields (each as `_low`, `_mode`, `_high`)

- **import_value_usd_m** - annual U.S. import value of the good, in $ millions.
  Source: HTS-level import statistics (USITC / Census USA Trade Online).

- **premium_pct** - domestic-minus-import unit cost as a fraction of the import
  price (0.5 = domestic production costs 50% more). The gross cost gap before the
  endogenous-entry adjustment. Source: producer-price series, industry cost
  studies, engineering reference costs (validate against engineering references
  before publication).

- **entry_relief** - the fraction of the gross premium that *remains* after latent
  entry and diversification (1.0 = the market self-corrects not at all and the
  full gap stands; 0.0 = the market fully supplies the capacity on its own). This
  is the counterfactual adjustment of Section 4.1: the premium is measured against
  the competitive price after entry, not the prevailing sole-source price. High
  for goods under monopoly plus active export controls; low where credible
  alternative suppliers would enter on a price rise. Source: supplier-capacity
  scans, trade elasticities, expert judgment.

- **p_annual** - annual probability that the foreign source is lost (sanction,
  embargo, seizure, coercion, or natural-hazard interruption at the producing
  location). A prior, not a frequency. Section 4.2. Source: historical incident
  base rates plus structured elicitation; widen the band rather than guess a point.

- **cascade_usd_m_yr** - the downstream cascade cost to the U.S. economy *per year*
  of being without the good, from the MED accounting - not the input's replacement
  price, but the ultimate cost of the loss. Section 4.3. Source: MED per-good cost
  model (companion work); pending that, an order-of-magnitude prior with a wide band.

- **ttr_years** - time to recover: years to qualify an alternative source or stand
  up replacement capacity. Source: qualification and construction lead times
  (e.g., API requalification, mineral-processing plant build-out).

- **tts_years** - time to survive: years the system can run on existing buffers,
  inventory, and stockpiles before the cascade begins. Source: inventory and
  strategic-stockpile levels.

The exposure window that drives severity is `max(0, ttr - tts)`.

## Metadata

- **id** - short unique code. **name**, **sector** - labels.
- **confidence** - `hard` | `medium` | `soft`. Weights the priority schedule
  (1.0 / 0.6 / 0.3) so that well-evidenced hedges are funded ahead of speculative
  ones at equal net value. Tag `hard` only where the bands rest on primary sources.
- **correlation_group** - goods that would plausibly fail together (e.g., all
  `minerals_china`). Reserved for correlated-shock scenarios; populate it now so
  the scenario layer can use it without re-collection.
- **source** - provenance note for the bands. Keep it specific.

## Instrument menu (`instruments.csv`)

Each instrument transforms a good's risk and cost. Columns: `p_mult` (multiplier
on disruption probability), `s_mult` (multiplier on severity given disruption),
`ttr_mult` (multiplier on recovery time), `tts_add_years` (years of survival the
instrument adds, e.g., a stockpile), `premium_mult` (fraction of the full reshoring
premium paid annually), `flexible` (whether it carries an escalation option), and
`exercise_cost_mult` (the option strike, as a fraction of the extra premium to go
full-domestic). The default menu - open trade, stockpile, diversify, friend-shore,
warm capacity, full reshore - is structural and meant to be tuned, not taken as
estimated.

## Collection priority

Lead with the confidence-hard chokepoints (active export controls, primary-sourced
concentration) and let the bands be honest elsewhere. A good with wide bands costs
nothing to include: it will surface as COLLECT DATA and tell you exactly where the
next unit of research effort buys the most decision value.
