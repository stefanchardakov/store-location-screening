# Data (not committed; place in data/raw/)
| Save as | What | Where |
|---|---|---|
| `ts007a_lsoa.csv` | Census 2021 age table, LSOA file from the zip | https://www.nomisweb.co.uk/output/census/2021/census2021-ts007a.zip |
| `iod2025_file7.csv` | Indices of Deprivation 2025, File 7 | https://www.gov.uk/government/statistics/english-indices-of-deprivation-2025 |
| `geolytix.csv` | Retail Points v51 CSV | https://geolytix.com/blog/supermarket-retail-points/ |
| `lsoa_latlong.csv` | LSOA central points | https://github.com/drkane/geo-lookups |
| `osm_health_beauty.csv` | Competitor shops from OpenStreetMap (ODbL) | Run the query below at https://overpass-turbo.eu and export the raw data |

```
[out:csv(::type,::id,::lat,::lon,name,brand,shop,amenity;true;"|")][timeout:90][bbox:53.30,-2.76,53.71,-1.88];(nwr[shop~"^(chemist|variety_store)$"];nwr[amenity=pharmacy];nwr[shop][name~"^(boots|savers|superdrug|b ?& ?m|home bargains|bodycare)( |$)",i];);out center;
```
The map changes over time, so a later download can give slightly different counts.
