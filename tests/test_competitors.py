"""Check which shops count as competitors, using made-up rows."""
from pathlib import Path

import duckdb
import pytest

SQL = (Path(__file__).resolve().parents[1] / "sql" / "02_anchors.sql").read_text()

SHOPS = [  # name, brand, shop, amenity
    ("Savers", "Savers", "chemist", None),
    ("Boots", "Boots", None, "pharmacy"),
    ("B&M Express", None, "convenience", None),
    ("Boots Opticians", "Boots", "optician", None),
    ("Corner Pharmacy", None, None, "pharmacy"),
    ("Corner Bargain Shop", None, "variety_store", None),
]


def count(pharmacies):
    con = duckdb.connect()
    con.execute("CREATE TABLE raw_stores (id INT, retailer TEXT, fascia TEXT, lat_wgs DOUBLE, long_wgs DOUBLE)")
    con.execute('CREATE TABLE raw_osm ("@lat" DOUBLE, "@lon" DOUBLE, name TEXT, brand TEXT, shop TEXT, amenity TEXT)')
    for i, row in enumerate(SHOPS):
        con.execute("INSERT INTO raw_osm VALUES (?, ?, ?, ?, ?, ?)", [53.5 + i / 100, -2.2, *row])
    con.execute(SQL.replace("$pharmacies", pharmacies))
    return con.execute("SELECT count(*) FROM competitor_shops").fetchone()[0]


@pytest.mark.parametrize("pharmacies, expected", [("false", 3), ("true", 4)])
def test_competitor_definition(pharmacies, expected):
    assert count(pharmacies) == expected
