# Resilience Premium Valuation - Results

Generated 2026-06-05 11:00 UTC | seed 20260605 | 20,000 draws | horizon 20y | discount band (0.02, 0.04, 0.07)

All values are present-value bands over the input and discount-rate priors, reported as median [p10, p90] in $M. A decision is HEDGE only where net resilience value is positive at the 10th percentile (sign robust). COLLECT DATA means positive in expectation but not robust; TRADE means open trade wins.

## Per-good decisions

| Good | Conf. | Decision | Instrument | Net resilience value (PV) | Unhedged exposure (PV) |
|---|---|---|---|---|---|
| Advanced logic chips (<7nm) (ADV) | medium | HEDGE (robust) | warm_capacity | $585.4B [$237.2B, $1,317.8B] | $655.7B [$277.6B, $1,432.2B] |
| Rare-earth magnets/separation (REE) | hard | HEDGE (robust) | full_reshore | $258.2B [$125.3B, $492.8B] | $262.7B [$129.5B, $497.5B] |
| Gallium (GA) | hard | HEDGE (robust) | full_reshore | $115.8B [$57.1B, $216.8B] | $116.0B [$57.3B, $217.0B] |
| Natural graphite/anode (GR) | hard | HEDGE (robust) | full_reshore | $65.6B [$29.8B, $132.3B] | $67.7B [$32.0B, $134.5B] |
| Germanium (GE) | hard | HEDGE (robust) | full_reshore | $57.8B [$26.4B, $112.4B] | $58.0B [$26.6B, $112.6B] |
| Tungsten (W) | hard | HEDGE (robust) | full_reshore | $38.4B [$17.1B, $77.4B] | $39.7B [$18.3B, $78.8B] |
| Heparin API (porcine) (HEP) | hard | HEDGE (robust) | full_reshore | $30.6B [$12.7B, $63.9B] | $32.4B [$14.7B, $65.9B] |
| Yttrium (Y) | hard | HEDGE (robust) | full_reshore | $27.1B [$12.2B, $53.9B] | $27.5B [$12.6B, $54.3B] |
| Beta-lactam APIs (6-APA) (BLAC) | hard | HEDGE (robust) | full_reshore | $28.3B [$11.7B, $59.0B] | $31.1B [$14.5B, $61.8B] |
| Antimony (SB) | hard | HEDGE (robust) | full_reshore | $23.2B [$10.2B, $46.6B] | $24.0B [$11.1B, $47.5B] |
| Vancomycin API (VAN) | hard | HEDGE (robust) | full_reshore | $17.0B [$7.2B, $35.4B] | $17.9B [$8.0B, $36.2B] |
| Magnesium metal (MG) | medium | HEDGE (robust) | full_reshore | $20.0B [$7.7B, $43.9B] | $20.8B [$8.6B, $44.8B] |
| Solar PV modules (SOLAR) | medium | COLLECT DATA | diversify | $3.0B [$-68M, $8.6B] | $6.0B [$2.4B, $13.5B] |
| Lithium chemicals (LI) | soft | HEDGE (robust) | warm_capacity | $15.0B [$5.9B, $33.5B] | $16.1B [$6.5B, $35.7B] |
| Acetaminophen API (ACET) | medium | HEDGE (robust) | warm_capacity | $5.9B [$2.4B, $12.7B] | $6.5B [$2.8B, $13.7B] |
| Consumer electronics assembly (ELEC) | soft | TRADE | open_trade | $0M [$0M, $0M] | $2.0B [$772M, $4.7B] |
| Apparel and textiles (APP) | soft | TRADE | open_trade | $0M [$0M, $0M] | $175M [$23M, $537M] |
| Furniture (FURN) | soft | TRADE | open_trade | $0M [$0M, $0M] | $135M [$17M, $413M] |

## Priority schedule (confidence-weighted, under capacity budget)

Capacity budget: $12.0B PV. Committed: $11.5B.

| # | Good | Instrument | Priority score | Hedge cost (PV) | Benefit/cost | Cumulative | Status |
|---|---|---|---|---|---|---|---|
| 1 | Gallium | full_reshore | $57.1B | $124M | 461.06 | $124M | funded |
| 2 | Germanium | full_reshore | $26.4B | $150M | 176.07 | $274M | funded |
| 3 | Yttrium | full_reshore | $12.2B | $271M | 44.96 | $545M | funded |
| 4 | Rare-earth magnets/separation | full_reshore | $125.3B | $3.4B | 37.11 | $3.9B | funded |
| 5 | Natural graphite/anode | full_reshore | $29.8B | $1.6B | 18.45 | $5.5B | funded |
| 6 | Tungsten | full_reshore | $17.1B | $954M | 17.88 | $6.5B | funded |
| 7 | Acetaminophen API | warm_capacity | $1.5B | $83M | 17.57 | $6.6B | funded |
| 8 | Advanced logic chips (<7nm) | warm_capacity | $142.3B | $8.8B | 16.16 | $6.6B | deferred |
| 9 | Antimony | full_reshore | $10.2B | $646M | 15.79 | $7.2B | funded |
| 10 | Vancomycin API | full_reshore | $7.2B | $669M | 10.70 | $7.9B | funded |
| 11 | Heparin API (porcine) | full_reshore | $12.7B | $1.4B | 9.19 | $9.3B | funded |
| 12 | Magnesium metal | full_reshore | $4.6B | $642M | 7.16 | $9.9B | funded |
| 13 | Lithium chemicals | warm_capacity | $1.8B | $269M | 6.53 | $10.2B | funded |
| 14 | Beta-lactam APIs (6-APA) | full_reshore | $11.7B | $2.2B | 5.23 | $10.2B | deferred |
| 15 | Solar PV modules | diversify | $1.8B | $1.3B | 1.34 | $11.5B | funded |

## Exposure-index cross-check (Section 4.6)

Top-tier agreement between the priority schedule and the exposure ranking: 88%.

Highest unhedged tail exposure (regardless of spend):

1. Advanced logic chips (<7nm) (ADV) - $655.7B
2. Rare-earth magnets/separation (REE) - $262.7B
3. Gallium (GA) - $116.0B
4. Natural graphite/anode (GR) - $67.7B
5. Germanium (GE) - $58.0B
6. Tungsten (W) - $39.7B
7. Heparin API (porcine) (HEP) - $32.4B
8. Beta-lactam APIs (6-APA) (BLAC) - $31.1B

**High-exposure / low-priority flags** (inspect): BLAC

## Per-good instrument detail

### Gallium (GA) - Semiconductors/defense

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $29.0B | $15.6B | $50.7B |
| diversify | $85.0B | $42.3B | $158.0B |
| friend_shore | $94.8B | $46.9B | $176.5B |
| warm_capacity | $108.3B | $53.2B | $204.4B |
| full_reshore (chosen) | $115.8B | $57.1B | $216.8B |

### Germanium (GE) - Fiber/IR optics/semiconductors

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $16.6B | $8.5B | $29.6B |
| diversify | $42.7B | $19.9B | $82.3B |
| friend_shore | $47.4B | $21.8B | $91.8B |
| warm_capacity | $54.3B | $25.0B | $106.1B |
| full_reshore (chosen) | $57.8B | $26.4B | $112.4B |

### Rare-earth magnets/separation (REE) - Defense/EV/electronics

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $56.7B | $29.6B | $100.4B |
| diversify | $191.3B | $94.7B | $360.5B |
| friend_shore | $213.2B | $105.0B | $403.7B |
| warm_capacity | $242.7B | $118.7B | $466.0B |
| full_reshore (chosen) | $258.2B | $125.3B | $492.8B |

### Tungsten (W) - Tooling/munitions/aerospace

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $10.3B | $5.0B | $18.8B |
| diversify | $29.3B | $13.6B | $57.6B |
| friend_shore | $32.3B | $14.8B | $64.1B |
| warm_capacity | $36.9B | $16.9B | $73.8B |
| full_reshore (chosen) | $38.4B | $17.1B | $77.4B |

### Natural graphite/anode (GR) - Batteries/defense

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $17.5B | $8.7B | $32.3B |
| diversify | $49.9B | $23.6B | $98.7B |
| friend_shore | $55.1B | $25.8B | $109.6B |
| warm_capacity | $63.0B | $29.5B | $126.1B |
| full_reshore (chosen) | $65.6B | $29.8B | $132.3B |

### Yttrium (Y) - Defense/electronics/phosphors

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $6.9B | $3.4B | $12.8B |
| diversify | $20.1B | $9.2B | $39.5B |
| friend_shore | $22.4B | $10.2B | $44.1B |
| warm_capacity | $25.6B | $11.6B | $50.9B |
| full_reshore (chosen) | $27.1B | $12.2B | $53.9B |

### Antimony (SB) - Munitions/flame retardant/semis

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $7.5B | $3.7B | $13.6B |
| diversify | $17.9B | $8.3B | $35.1B |
| friend_shore | $19.6B | $9.0B | $38.8B |
| warm_capacity | $22.5B | $10.3B | $44.8B |
| full_reshore (chosen) | $23.2B | $10.2B | $46.6B |

### Heparin API (porcine) (HEP) - Pharma/anticoagulant

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $11.7B | $5.7B | $22.0B |
| diversify | $23.5B | $10.6B | $47.5B |
| friend_shore | $26.1B | $11.6B | $53.1B |
| warm_capacity | $29.9B | $13.3B | $61.6B |
| full_reshore (chosen) | $30.6B | $12.7B | $63.9B |

### Beta-lactam APIs (6-APA) (BLAC) - Pharma/antibiotics

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $9.0B | $4.4B | $16.6B |
| diversify | $22.3B | $10.3B | $44.3B |
| friend_shore | $24.7B | $11.3B | $49.5B |
| warm_capacity | $28.1B | $12.8B | $57.0B |
| full_reshore (chosen) | $28.3B | $11.7B | $59.0B |

### Vancomycin API (VAN) - Pharma/last-resort antibiotic

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $6.5B | $3.1B | $12.1B |
| diversify | $13.0B | $5.8B | $26.2B |
| friend_shore | $14.4B | $6.4B | $29.3B |
| warm_capacity | $16.6B | $7.3B | $33.9B |
| full_reshore (chosen) | $17.0B | $7.2B | $35.4B |

### Magnesium metal (MG) - Defense alloys/aluminum

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $6.5B | $2.8B | $12.9B |
| diversify | $15.5B | $6.4B | $33.2B |
| friend_shore | $17.0B | $6.9B | $36.6B |
| warm_capacity | $19.6B | $8.0B | $42.5B |
| full_reshore (chosen) | $20.0B | $7.7B | $43.9B |

### Advanced logic chips (<7nm) (ADV) - Semiconductors

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $136.9B | $57.5B | $283.7B |
| diversify | $470.9B | $196.1B | $1,030.3B |
| friend_shore | $517.8B | $209.9B | $1,146.4B |
| warm_capacity (chosen) | $585.4B | $237.2B | $1,317.8B |
| full_reshore | $574.0B | $194.3B | $1,348.8B |

### Lithium chemicals (LI) - Batteries

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $6.7B | $2.9B | $13.7B |
| diversify | $12.1B | $4.8B | $26.6B |
| friend_shore | $12.8B | $4.9B | $28.9B |
| warm_capacity (chosen) | $15.0B | $5.9B | $33.5B |
| full_reshore | $13.5B | $3.6B | $33.0B |

### Solar PV modules (SOLAR) - Energy

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $2.1B | $59M | $5.4B |
| diversify (chosen) | $3.0B | $-68M | $8.6B |
| friend_shore | $799M | $-3.7B | $7.1B |
| warm_capacity | $2.6B | $-1.7B | $9.7B |
| full_reshore | $-14.5B | $-33.1B | $-2.3B |

### Acetaminophen API (ACET) - Pharma/analgesic

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade | $0M | $0M | $0M |
| stockpile | $2.3B | $1.1B | $4.6B |
| diversify | $4.7B | $2.0B | $9.8B |
| friend_shore | $5.1B | $2.1B | $11.0B |
| warm_capacity (chosen) | $5.9B | $2.4B | $12.7B |
| full_reshore | $5.7B | $1.9B | $12.9B |

### Consumer electronics assembly (ELEC) - Electronics

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade (chosen) | $0M | $0M | $0M |
| stockpile | $-1.6B | $-4.0B | $228M |
| diversify | $-2.2B | $-5.5B | $273M |
| friend_shore | $-7.9B | $-15.9B | $-3.0B |
| warm_capacity | $-5.2B | $-11.3B | $-1.2B |
| full_reshore | $-47.1B | $-86.9B | $-23.5B |

### Apparel and textiles (APP) - Consumer

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade (chosen) | $0M | $0M | $0M |
| stockpile | $-5.4B | $-10.7B | $-2.5B |
| diversify | $-7.2B | $-14.4B | $-3.3B |
| friend_shore | $-18.4B | $-36.2B | $-8.6B |
| warm_capacity | $-13.7B | $-27.1B | $-6.4B |
| full_reshore | $-92.9B | $-181.7B | $-43.9B |

### Furniture (FURN) - Consumer

| Instrument | NRV median | p10 | p90 |
|---|---|---|---|
| open_trade (chosen) | $0M | $0M | $0M |
| stockpile | $-1.9B | $-3.7B | $-811M |
| diversify | $-2.5B | $-5.0B | $-1.1B |
| friend_shore | $-6.6B | $-12.6B | $-3.1B |
| warm_capacity | $-4.9B | $-9.4B | $-2.2B |
| full_reshore | $-33.4B | $-63.8B | $-15.9B |
