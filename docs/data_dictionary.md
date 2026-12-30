# Data dictionary (outputs/all_areas.csv)
| Column | Meaning |
|---|---|
| lsoa_code, lsoa_name | 2021 Lower layer Super Output Area |
| district | Local authority |
| latitude, longitude | Central point of the area |
| catchment_population | Residents of areas whose centre is within 1 km |
| income_deprivation | IoD 2025 income score (rate), population weighted over the catchment |
| share_aged_20_44 | Share of catchment aged 20 to 44 (context only, not scored) |
| grocery_stores | Grocery stores within 500 m |
| competitors | Listed competitor shops within 500 m (fewer scores higher) |
| score | Weighted percentile score, 0 to 100 |
| top50_share | Share of 5,000 random weightings in which the area ranks in the top 50 |
| rank | 1 is the highest score |
| rank_800m, rank_1000m, rank_1500m | (shortlist only) rank with that catchment; store radius is half of it |
