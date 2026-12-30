-- Straight-line (haversine) distance in metres.
CREATE OR REPLACE MACRO metres(lat1, lon1, lat2, lon2) AS
  2 * 6371000 * asin(sqrt( pow(sin(radians(lat2 - lat1) / 2), 2)
    + cos(radians(lat1)) * cos(radians(lat2)) * pow(sin(radians(lon2 - lon1) / 2), 2) ));

CREATE OR REPLACE TABLE people AS
SELECT c.lsoa_code,
       SUM(a.population) AS catchment_population,
       SUM(a.income_deprivation * a.population) / SUM(a.population) AS income_deprivation,
       SUM(a.aged_20_44) / SUM(a.population) AS share_aged_20_44
FROM candidates c
JOIN areas a
  ON abs(a.latitude - c.latitude) < $catchment / 100000.0
 AND abs(a.longitude - c.longitude) < $catchment / 55000.0
 AND metres(c.latitude, c.longitude, a.latitude, a.longitude) <= $catchment
GROUP BY c.lsoa_code;

CREATE OR REPLACE TABLE footfall AS
SELECT c.lsoa_code, COUNT(s.id) AS grocery_stores
FROM candidates c
LEFT JOIN anchors s
  ON abs(s.latitude - c.latitude) < $anchor / 100000.0
 AND abs(s.longitude - c.longitude) < $anchor / 55000.0
 AND metres(c.latitude, c.longitude, s.latitude, s.longitude) <= $anchor
GROUP BY c.lsoa_code;

CREATE OR REPLACE TABLE competition AS
SELECT c.lsoa_code, COUNT(s.latitude) AS competitors
FROM candidates c
LEFT JOIN competitor_shops s
  ON abs(s.latitude - c.latitude) < $anchor / 100000.0
 AND abs(s.longitude - c.longitude) < $anchor / 55000.0
 AND metres(c.latitude, c.longitude, s.latitude, s.longitude) <= $anchor
GROUP BY c.lsoa_code;

CREATE OR REPLACE TABLE features AS
SELECT c.lsoa_code, c.lsoa_name, c.district, c.latitude, c.longitude,
       p.catchment_population, p.income_deprivation, p.share_aged_20_44, f.grocery_stores, m.competitors
FROM candidates c
JOIN people p USING (lsoa_code)
JOIN footfall f USING (lsoa_code)
JOIN competition m USING (lsoa_code)
ORDER BY c.lsoa_code;
