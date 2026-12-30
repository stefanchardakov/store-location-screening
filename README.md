# Store location screening: Greater Manchester

**Question:** where should a value health and beauty retailer look first for a new store?

![Screening score map](images/score_map.png)

## Answer in brief
Longsight scores highest of 1,702 areas and stays in the top 3 across three distance settings. Cheetham Hill and Daubhill (Bolton) are next to visit. See [recommendation.md](recommendation.md) for the shortlist and its limits.

## Method
| Factor | Measure | Weight |
|---|---|---|
| Customers nearby | Residents within 1 km (Census 2021) | 40% |
| Value demand | Population-weighted income deprivation rate within 1 km (IoD 2025) | 30% |
| Passing trade | Grocery stores within 500 m (Geolytix) | 30% |

Each factor is converted to a percentile rank, then weighted into a score from 0 to 100. Two checks test whether the result depends on my choices:
- **Weights:** 5,000 random weightings; `top50_share` is how often an area stays in the top 50.
- **Distances:** ranks recalculated at 800, 1,000 and 1,500 m catchments.

## Outputs
- `outputs/scorecard.xlsx`: change the weights and the top 25 recalculates
- `outputs/shortlist.csv`, `outputs/all_areas.csv`
- [recommendation.md](recommendation.md), [decisions.md](decisions.md), [data dictionary](docs/data_dictionary.md)

## Reproduce
1. Download the four files listed in [data/README.md](data/README.md) into `data/raw/`.
2. `pip install -r requirements.txt`
3. `python src/run.py`
4. `python -m pytest tests`

## Limitations
- No competitor data, sales, footfall counts, rents or vacant units. This is screening, not forecasting.
- Distances are straight lines, ignoring roads, rivers and tram lines.
- Area locations are central points, not population-weighted centres.
- Population is from March 2021; income deprivation is an area measure, not household income.
- Catchments include neighbouring areas in England and Wales just outside Greater Manchester.

## Sources and attribution
- Office for National Statistics, Census 2021, via Nomis. Open Government Licence v3.0.
- MHCLG, English Indices of Deprivation 2025. Open Government Licence v3.0.
- [Geolytix Retail Points](https://geolytix.com/blog/supermarket-retail-points/) v51 (December 2026), Geolytix open data licence. Contains Ordnance Survey, Royal Mail and National Statistics data © Crown copyright and database right.
- Area central points from [drkane/geo-lookups](https://github.com/drkane/geo-lookups), sourced from the ONS Geoportal, Open Government Licence v3.0.

Code is MIT licensed. The data keeps its own licences.
