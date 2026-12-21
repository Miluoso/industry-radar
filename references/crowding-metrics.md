# Competition crowding metrics — measuring "hot but saturated"

The original document treats crowding as a first-class dimension: "which fields
look hot but are already crowded". This file defines how to measure it without
collapsing several different things into one score.

**Core warning:** few competitors is not automatically good news. It can mean weak
demand, a small market, a high technical barrier, or a broken business model.
Always read crowding together with demand evidence and the reference class.

## Six observable metrics (keep them separate)

| Metric | Definition | Data source | What a high value means |
|---|---|---|---|
| **CR5** | Combined share of the top 5 products by relevant usage/revenue | Product revenue, install base, category reports | Concentrated market; hard to enter unless you differentiate sharply |
| **HHI** | Sum of squared market shares (0–10,000) | Same as CR5 | >2,500 highly concentrated; 1,500–2,500 moderate; <1,500 fragmented |
| **New entrant rate** | New products in category per quarter, 4-quarter trend | Product Hunt, GitHub, launch databases | High = attention and capital flowing in; may precede saturation |
| **Feature homogeneity** | Share of top-N products claiming the same core features | Product docs, pricing pages | High = undifferentiated; a feature race is likely |
| **Price-band spread** | Ratio of highest to lowest median paid tier among top products | Pricing pages | Narrow = price competition; wide = segmentation room |
| **Switching cost** | Data migration + integration + learning cost users face | Reviews, interviews, docs | High = incumbents defended, but also high barrier for you |

Do not average these into a single "crowding score". The point is to show the shape
of the market, not to rank it.

## Three derived signals

### Supply-to-demand ratio
`normalized demand signals ÷ normalized product count`, both measured over the
same window and same sources.

- High ratio: demand outruns visible supply — **candidate**, not proof. Check
  whether the demand is real (tier A/B) and whether supply is simply hidden.
- Low ratio: supply chases weak demand — likely a red ocean or a phantom market.
- **Never compute this from a single platform.** GitHub supply × Google demand is
  the classic mistake: search intent is not willingness to pay.

### New-product survival rate
Of products launched in the category in the last 12–24 months, what share are still
active (shipped an update, kept a paid tier, retained a team)?

- Use official release feeds, changelogs and repository activity.
- Reference-class base rate beats intuition: state it in natural frequencies
  ("3 of 12 still active"), not percentages.

### Review-gap signal
For the top products, the recurring complaints in reviews and community threads:

- If every leading product is criticized for the same thing → real unmet need,
  even in a crowded market.
- If complaints are unique per product → fragmentation, probably no single gap.
- If complaints are about price only → the gap may be a business model, not a feature.

## Workaround signals (hidden supply)

Markets can be crowded with *products* and still have unmet demand because users
patch it themselves. Look for:

- Repeated manual steps, copy-paste chains, spreadsheet templates
- Multiple tools stitched together to do one job
- Self-built scripts, internal tools, shared "how I do it" posts
- Paid human services doing what software claims to do

These are **candidates** only. Verify frequency, affected population, loss size and
willingness to pay before treating them as a gap. See `research-methods.md` on
hidden demand.

## How to report crowding in an opportunity card

Use this structure, with each line carrying its own evidence tier:

```
- CR5: {{value}} — {{tier}} — {{source + date}}
- HHI: {{value}} — {{tier}} — {{source + date}}
- New entrants (4q): {{trend}} — {{tier}} — {{source + date}}
- Feature homogeneity: {{share}} — {{tier}} — {{source + date}}
- Price band: {{low}}–{{high}} — {{tier}} — {{source + date}}
- Switching cost: {{description}} — {{tier}} — {{source + date}}
- Workaround signals: {{...}} — {{tier}} — {{source + date}}
- Interpretation: {{supply scarce / supply rising / crowding / head concentration / niche space}}
- Counter-check: {{is low crowding actually weak demand? show base rate}}
```

**Allowed conclusions:** supply scarce, supply rising, crowding increasing, head
concentrated, homogeneous, niche space remains. **Not allowed:** "blue ocean" or
"no competitors" without a demand check and a named reference class.
