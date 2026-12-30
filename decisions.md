# Decisions
- **LSOAs as candidate points.** They are small, consistent and join directly across the public datasets. A real search would then look for units.
- **Percentile ranks, not raw values.** People, rates and store counts have different units, and ranks limit the pull of extreme values. The cost: the size of a gap is lost.
- **Grocery stores as passing trade.** A proxy, not a footfall count. Petrol, travel, hospital and non-food formats are excluded.
- **Age left out of the score.** I had no evidence on how age affects demand for this format.
- **Weights are judgement.** With no sales data they cannot be estimated, so the random-weight test and the editable workbook show their effect.
- **2 km spacing in the shortlist.** Stops ten near-identical neighbouring areas filling it.
- **Competitors.** Chemists, plus Boots, Savers, Superdrug, B&M, Home Bargains and Bodycare, from OpenStreetMap. Opticians and hearing centres are excluded.
- **Independent pharmacies left out.** I treat them as mainly prescription businesses. This matters: counting them moves Longsight from 1st to 7th, so I report both.

## Weights
| Factor | Weight | Reason |
|---|---|---|
| People within 1 km | 35% | A shop needs customers nearby, so this is largest. |
| Income deprivation | 25% | Suggests demand for value pricing, but describes an area, not what people buy. |
| Grocery stores within 500 m | 25% | A stand-in for passing trade, not a footfall count. |
| Fewer competitors within 500 m | 15% | Smallest: the map can miss shops, and rivals can also show that a spot trades well. |

The competitor factor has a sharp effect. Most areas (1,427 of 1,702) have none within 500 m, so having even one lowers an area's rank noticeably. Daubhill (Bolton 021D), third before competitors were added, has 5 and fell to 60th.
