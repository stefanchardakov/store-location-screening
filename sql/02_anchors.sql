-- Grocery stores that bring regular shoppers past a unit. Petrol forecourt, travel,
-- hospital and non-food formats are left out.
CREATE OR REPLACE TABLE anchors AS
SELECT id, retailer, fascia, lat_wgs AS latitude, long_wgs AS longitude
FROM raw_stores
WHERE NOT regexp_matches(fascia, '(?i)(PFS|Esso| BP$|MSA|Hospital|Travel|Clothing|Outlet|Living|To Go)');
