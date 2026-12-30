import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from scoring import metres, score, shortlist, top_share


def frame():
    return pd.DataFrame({"lsoa_code": list("abcd"),
                         "catchment_population": [100, 200, 300, 400],
                         "income_deprivation": [0.1, 0.2, 0.3, 0.4],
                         "grocery_stores": [0, 1, 2, 3],
                         "competitors": [3, 2, 1, 0],
                         "latitude": [53.50, 53.60, 53.601, 53.70],
                         "longitude": [-2.2, -2.2, -2.2, -2.2]})


def test_best_on_every_factor_scores_100():
    assert score(frame())[3] == 100


def test_one_degree_of_latitude_is_about_111_km():
    assert abs(metres(53, -2, 54, -2) - 111_195) < 50


def test_shortlist_skips_near_neighbours():
    df = frame()
    df["score"] = score(df)
    assert list(shortlist(df, n=3, spacing=2000).lsoa_code) == ["d", "c", "a"]


def test_dominant_area_is_always_in_the_top():
    assert top_share(frame(), n=1, draws=200)[3] == 1


def test_more_competitors_lowers_the_score():
    df = frame()
    crowded = df.copy()
    crowded.loc[3, "competitors"] = 9
    assert score(crowded)[3] < score(df)[3]
