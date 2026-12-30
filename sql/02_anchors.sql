-- Grocery stores that bring regular shoppers past a unit. Petrol forecourt, travel,
-- hospital and non-food formats are left out.
CREATE OR REPLACE TABLE anchors AS
SELECT id, retailer, fascia, lat_wgs AS latitude, long_wgs AS longitude
FROM raw_stores
WHERE NOT regexp_matches(fascia, '(?i)(PFS|Esso| BP$|MSA|Hospital|Travel|Clothing|Outlet|Living|To Go)');

-- Direct competitors: chemists, plus named health, beauty and value chains.
-- Independent prescription pharmacies are left out unless $pharmacies is true.
CREATE OR REPLACE TABLE competitor_shops AS
SELECT DISTINCT round("@lat", 4) AS latitude, round("@lon", 4) AS longitude
FROM raw_osm
WHERE NOT regexp_matches(concat_ws(' ', name, brand), '(?i)(optician|hearing)')
  AND (shop = 'chemist'
       OR regexp_matches(concat_ws(' ', name, brand), '(?i)\b(boots|savers|superdrug|b&m|home bargains|bodycare)\b')
       OR ($pharmacies AND amenity = 'pharmacy'));
