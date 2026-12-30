-- Every LSOA with a location and population (neighbours outside Greater Manchester are kept,
-- so that catchments at the boundary are not cut off).
CREATE OR REPLACE TABLE areas AS
SELECT c."geography code" AS lsoa_code,
       c."geography"      AS lsoa_name,
       c."Age: Total"     AS population,
       c."Age: Aged 20 to 24 years" + c."Age: Aged 25 to 29 years" + c."Age: Aged 30 to 34 years"
         + c."Age: Aged 35 to 39 years" + c."Age: Aged 40 to 44 years" AS aged_20_44,
       i."Income Score (rate)" AS income_deprivation,
       i."Local Authority District name (2024)" AS district,
       l.latitude, l.longitude
FROM raw_census c
JOIN raw_latlong l ON l.LSOACD = c."geography code"
JOIN raw_iod i     ON i."LSOA code (2021)" = c."geography code";

CREATE OR REPLACE TABLE candidates AS
SELECT * FROM areas
WHERE district IN ('Bolton','Bury','Manchester','Oldham','Rochdale','Salford',
                   'Stockport','Tameside','Trafford','Wigan');
