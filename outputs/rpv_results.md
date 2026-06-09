# Resilience Premium Valuation - Results

Generated 2026-06-09 10:03 UTC | seed 20260605 | 20,000 draws | horizon 20y | discount band (0.02, 0.04, 0.07)

All values are present-value bands over the input and discount-rate priors, reported as median [p10, p90] in $M. A decision is HEDGE only where net resilience value is positive at the 10th percentile (sign robust). COLLECT DATA means positive in expectation but not robust; TRADE means open trade wins.

## Per-good decisions

| Good | Conf. | Decision | Instrument | Net resilience value (PV) | Unhedged exposure (PV) |
|---|---|---|---|---|---|
| Crude oil via Strait of Hormuz (OIL) | hard | COLLECT DATA | warm_capacity | $615.3B [$-32.9B, $1,830.1B] | $724.6B [$76.6B, $1,963.2B] |
| Advanced logic chips (<7nm) (ADV) | medium | HEDGE (robust) | full_reshore | $2,226.5B [$737.4B, $5,494.2B] | $2,306.5B [$816.7B, $5,587.0B] |
| Rare-earth magnets/separation (REE) | hard | HEDGE (robust) | full_reshore | $936.1B [$400.0B, $1,894.5B] | $940.8B [$404.8B, $1,899.1B] |
| Natural graphite/anode (GR) | hard | HEDGE (robust) | full_reshore | $308.8B [$128.9B, $658.7B] | $310.7B [$131.1B, $661.1B] |
| Tungsten (W) | hard | HEDGE (robust) | full_reshore | $223.3B [$88.4B, $484.3B] | $224.7B [$89.9B, $485.7B] |
| Gallium (GA) | hard | HEDGE (robust) | full_reshore | $206.1B [$85.9B, $433.5B] | $206.2B [$86.1B, $433.8B] |
| Germanium (GE) | hard | HEDGE (robust) | full_reshore | $112.5B [$45.2B, $238.9B] | $112.7B [$45.3B, $239.3B] |
| Beta-lactam APIs (6-APA) (BLAC) | hard | HEDGE (robust) | full_reshore | $109.1B [$42.6B, $236.6B] | $112.0B [$45.4B, $239.4B] |
| Heparin API (porcine) (HEP) | hard | HEDGE (robust) | full_reshore | $97.3B [$38.0B, $212.5B] | $99.2B [$39.9B, $214.5B] |
| Yttrium (Y) | hard | HEDGE (robust) | full_reshore | $95.5B [$36.6B, $208.4B] | $95.9B [$37.0B, $208.9B] |
| Antimony (SB) | hard | HEDGE (robust) | full_reshore | $80.7B [$31.2B, $177.9B] | $81.6B [$32.1B, $178.6B] |
| Vancomycin API (VAN) | hard | HEDGE (robust) | full_reshore | $54.9B [$21.3B, $119.5B] | $55.8B [$22.2B, $120.4B] |
| Magnesium metal (MG) | medium | HEDGE (robust) | full_reshore | $81.3B [$28.9B, $189.3B] | $82.2B [$29.8B, $190.3B] |
| Lithium chemicals (LI) | soft | HEDGE (robust) | warm_capacity | $59.3B [$20.3B, $143.5B] | $62.0B [$21.5B, $149.4B] |
| Acetaminophen API (ACET) | medium | HEDGE (robust) | full_reshore | $17.5B [$5.4B, $42.8B] | $18.3B [$6.2B, $43.7B] |
| Solar PV modules (SOLAR) | medium | HEDGE (robust) | warm_capacity | $13.1B [$1.8B, $38.1B] | $16.9B [$5.5B, $43.4B] |
| Consumer electronics assembly (ELEC) | soft | COLLECT DATA | stockpile | $544M [$-2.7B, $5.7B] | $5.5B [$1.6B, $14.8B] |
| Apparel and textiles (APP) | soft | TRADE | open_trade | $0M [$0M, $0M] | $279M [$28M, $1.0B] |
| Furniture (FURN) | soft | TRADE | open_trade | $0M [$0M, $0M] | $224M [$22M, $817M] |

## Priority schedule (confidence-weighted, under capacity budget)

Capacity budget: $12.0B PV. Committed: $10.7B.

| # | Good | Instrument | Priority score | Hedge cost (PV) | Benefit/cost | Cumulative | Status |
|---|---|---|---|---|---|---|---|
| 1 | Gallium | full_reshore | $85.9B | $124M | 693.41 | $124M | funded |
| 2 | Germanium | full_reshore | $45.2B | $150M | 301.02 | $274M | funded |
| 3 | Yttrium | full_reshore | $36.6B | $271M | 135.01 | $545M | funded |
| 4 | Rare-earth magnets/separation | full_reshore | $400.0B | $3.4B | 118.49 | $3.9B | funded |
| 5 | Tungsten | full_reshore | $88.4B | $954M | 92.71 | $4.9B | funded |
| 6 | Natural graphite/anode | full_reshore | $128.9B | $1.6B | 79.84 | $6.5B | funded |
| 7 | Antimony | full_reshore | $31.2B | $646M | 48.32 | $7.1B | funded |
| 8 | Vancomycin API | full_reshore | $21.3B | $669M | 31.80 | $7.8B | funded |
| 9 | Heparin API (porcine) | full_reshore | $38.0B | $1.4B | 27.39 | $9.2B | funded |
| 10 | Magnesium metal | full_reshore | $17.3B | $642M | 26.96 | $9.8B | funded |
| 11 | Lithium chemicals | warm_capacity | $6.1B | $269M | 22.68 | $10.1B | funded |
| 12 | Beta-lactam APIs (6-APA) | full_reshore | $42.6B | $2.2B | 19.10 | $10.1B | deferred |
| 13 | Crude oil via Strait of Hormuz | warm_capacity | $615.3B | $76.4B | 8.05 | $10.1B | deferred |
| 14 | Advanced logic chips (<7nm) | full_reshore | $442.5B | $58.7B | 7.54 | $10.1B | deferred |
| 15 | Acetaminophen API | full_reshore | $3.2B | $550M | 5.88 | $10.7B | funded |
| 16 | Solar PV modules | warm_capacity | $1.1B | $2.5B | 0.43 | $10.7B | deferred |
| 17 | Consumer electronics assembly | stockpile | $163M | $2.3B | 0.07 | $10.7B | deferred |

## Exposure-index cross-check (Section 4.6)

Top-tier agreement between the priority schedule and the exposure ranking: 100%.

Highest unhedged tail exposure (regardless of spend):

1. Advanced logic chips (<7nm) (ADV) - $2,306.5B
2. Rare-earth magnets/separation (REE) - $940.8B
3. Crude oil via Strait of Hormuz (OIL) - $724.6B
4. Natural graphite/anode (GR) - $310.7B
5. Tungsten (W) - $224.7B
6. Gallium (GA) - $206.2B
7. Germanium (GE) - $112.7B
8. Beta-lactam APIs (6-APA) (BLAC) - $112.0B

No high-exposure / low-priority divergences in the top tier.

## Per-good instrument detail

### Gallium (GA) - Semiconductors/defense

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $51.6B | $23.0B | $102.6B |
| diversify | $150.9B | $63.5B | $316.6B |
| friend_shore | $168.3B | $70.5B | $353.5B |
| warm_capacity | $192.7B | $80.4B | $408.3B |
| full_reshore (chosen) | $206.1B | $85.9B | $433.5B |

### Germanium (GE) - Fiber/IR optics/semiconductors

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $32.4B | $14.2B | $63.4B |
| diversify | $83.1B | $33.8B | $174.9B |
| friend_shore | $92.3B | $37.2B | $195.1B |
| warm_capacity | $105.8B | $42.5B | $224.6B |
| full_reshore (chosen) | $112.5B | $45.2B | $238.9B |

### Rare-earth magnets/separation (REE) - Defense/EV/electronics

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $204.3B | $92.8B | $387.0B |
| diversify | $685.1B | $295.8B | $1,377.9B |
| friend_shore | $765.4B | $329.5B | $1,543.6B |
| warm_capacity | $873.5B | $372.9B | $1,781.7B |
| full_reshore (chosen) | $936.1B | $400.0B | $1,894.5B |

### Tungsten (W) - Tooling/munitions/aerospace

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $58.7B | $24.6B | $117.2B |
| diversify | $166.7B | $67.2B | $355.6B |
| friend_shore | $184.0B | $73.8B | $396.2B |
| warm_capacity | $211.3B | $84.3B | $457.3B |
| full_reshore (chosen) | $223.3B | $88.4B | $484.3B |

### Natural graphite/anode (GR) - Batteries/defense

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $81.0B | $36.0B | $160.3B |
| diversify | $230.1B | $97.4B | $485.9B |
| friend_shore | $254.3B | $107.3B | $540.1B |
| warm_capacity | $291.2B | $121.8B | $622.8B |
| full_reshore (chosen) | $308.8B | $128.9B | $658.7B |

### Yttrium (Y) - Defense/electronics/phosphors

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $24.3B | $9.9B | $49.7B |
| diversify | $70.2B | $27.2B | $152.2B |
| friend_shore | $78.3B | $30.2B | $170.2B |
| warm_capacity | $89.4B | $34.4B | $196.2B |
| full_reshore (chosen) | $95.5B | $36.6B | $208.4B |

### Antimony (SB) - Munitions/flame retardant/semis

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $25.8B | $10.8B | $51.8B |
| diversify | $61.0B | $24.2B | $132.4B |
| friend_shore | $67.0B | $26.4B | $146.4B |
| warm_capacity | $77.2B | $30.4B | $169.4B |
| full_reshore (chosen) | $80.7B | $31.2B | $177.9B |

### Heparin API (porcine) (HEP) - Pharma/anticoagulant

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $36.4B | $15.7B | $72.6B |
| diversify | $72.1B | $29.0B | $155.0B |
| friend_shore | $80.5B | $32.2B | $173.9B |
| warm_capacity | $92.7B | $36.8B | $202.1B |
| full_reshore (chosen) | $97.3B | $38.0B | $212.5B |

### Beta-lactam APIs (6-APA) (BLAC) - Pharma/antibiotics

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $32.9B | $14.1B | $65.2B |
| diversify | $80.7B | $32.8B | $172.3B |
| friend_shore | $90.4B | $36.4B | $193.7B |
| warm_capacity | $103.1B | $41.4B | $223.8B |
| full_reshore (chosen) | $109.1B | $42.6B | $236.6B |

### Vancomycin API (VAN) - Pharma/last-resort antibiotic

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $20.5B | $8.6B | $40.7B |
| diversify | $40.6B | $16.2B | $87.2B |
| friend_shore | $45.3B | $17.9B | $97.8B |
| warm_capacity | $52.1B | $20.6B | $113.5B |
| full_reshore (chosen) | $54.9B | $21.3B | $119.5B |

### Magnesium metal (MG) - Defense alloys/aluminum

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $25.9B | $9.9B | $55.4B |
| diversify | $61.5B | $22.5B | $141.3B |
| friend_shore | $67.5B | $24.4B | $155.9B |
| warm_capacity | $77.8B | $28.2B | $181.4B |
| full_reshore (chosen) | $81.3B | $28.9B | $189.3B |

### Advanced logic chips (<7nm) (ADV) - Semiconductors

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $493.6B | $177.7B | $1,134.3B |
| diversify | $1,673.6B | $589.5B | $4,048.9B |
| friend_shore | $1,863.8B | $649.8B | $4,525.4B |
| warm_capacity | $2,124.0B | $730.2B | $5,235.8B |
| full_reshore (chosen) | $2,226.5B | $737.4B | $5,494.2B |

### Lithium chemicals (LI) - Batteries

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $26.2B | $9.8B | $58.5B |
| diversify | $47.2B | $16.5B | $112.6B |
| friend_shore | $50.9B | $17.4B | $122.7B |
| warm_capacity (chosen) | $59.3B | $20.3B | $143.5B |
| full_reshore | $59.3B | $18.8B | $146.6B |

### Solar PV modules (SOLAR) - Energy

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $8.4B | $2.1B | $20.4B |
| diversify | $11.5B | $2.6B | $31.4B |
| friend_shore | $9.7B | $-235M | $31.6B |
| warm_capacity (chosen) | $13.1B | $1.8B | $38.1B |
| full_reshore | $-3.9B | $-25.0B | $22.9B |

### Acetaminophen API (ACET) - Pharma/analgesic

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $6.6B | $2.4B | $14.7B |
| diversify | $13.2B | $4.5B | $31.5B |
| friend_shore | $14.7B | $4.9B | $35.3B |
| warm_capacity | $16.9B | $5.6B | $40.9B |
| full_reshore (chosen) | $17.5B | $5.4B | $42.8B |

### Consumer electronics assembly (ELEC) - Electronics

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile (chosen) | $544M | $-2.7B | $5.7B |
| diversify | $327M | $-3.9B | $7.3B |
| friend_shore | $-4.9B | $-13.3B | $3.3B |
| warm_capacity | $-1.9B | $-8.7B | $7.1B |
| full_reshore | $-42.6B | $-82.3B | $-18.4B |

### Apparel and textiles (APP) - Consumer

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade (chosen) | $0M | $0M | $0M |
| stockpile | $-5.2B | $-10.6B | $-2.3B |
| diversify | $-7.1B | $-14.2B | $-3.2B |
| friend_shore | $-18.3B | $-36.0B | $-8.5B |
| warm_capacity | $-13.5B | $-26.8B | $-6.2B |
| full_reshore | $-92.8B | $-181.6B | $-43.8B |

### Furniture (FURN) - Consumer

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade (chosen) | $0M | $0M | $0M |
| stockpile | $-1.8B | $-3.6B | $-661M |
| diversify | $-2.4B | $-4.8B | $-971M |
| friend_shore | $-6.4B | $-12.5B | $-2.9B |
| warm_capacity | $-4.7B | $-9.3B | $-2.0B |
| full_reshore | $-33.3B | $-63.6B | $-15.7B |

### Crude oil via Strait of Hormuz (OIL) - Energy

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $604.1B | $32.0B | $1,440.4B |
| diversify | $586.9B | $16.8B | $1,547.9B |
| friend_shore | $501.5B | $-63.3B | $1,520.8B |
| warm_capacity (chosen) | $615.3B | $-32.9B | $1,830.1B |
| full_reshore | $40.2B | $-743.9B | $1,285.5B |
