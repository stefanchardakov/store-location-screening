"""Build the screening outputs: python src/run.py"""
from pathlib import Path

import duckdb
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from excel import build_workbook
from scoring import WEIGHTS, score, shortlist, top_share

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
FILES = {"raw_latlong": "lsoa_latlong.csv", "raw_stores": "geolytix.csv",
         "raw_census": "ts007a_lsoa.csv", "raw_iod": "iod2025_file7.csv", "raw_osm": "osm_health_beauty.csv"}
SCENARIOS = {  # people, income deprivation, grocery stores, competitors
    "chosen": (35, 25, 25, 15),
    "previous (no competitors)": (40, 30, 30, 0),
    "equal": (25, 25, 25, 25),
    "demand led": (45, 35, 10, 10),
    "passing trade led": (25, 20, 45, 10),
    "avoid competition": (30, 20, 15, 35),
}


def features(con, catchment=1000, anchor=500, pharmacies=False):
    for name in ["01_areas", "02_anchors", "03_catchment"]:
        sql = (ROOT / "sql" / f"{name}.sql").read_text()
        sql = sql.replace("$pharmacies", str(pharmacies).lower())
        sql = sql.replace("$catchment", str(catchment)).replace("$anchor", str(anchor))
        con.execute(sql)
    return con.execute("SELECT * FROM features").df()


def main():
    con = duckdb.connect()
    for table, file in FILES.items():
        con.execute(f"CREATE TABLE {table} AS SELECT * FROM read_csv_auto('{(RAW / file).as_posix()}', sample_size=-1)")

    df = features(con)
    df["score"] = score(df)
    df["top50_share"] = top_share(df)
    df["rank"] = df["score"].rank(ascending=False, method="min").astype(int)
    picks = shortlist(df)

    # Do the picks survive different distance assumptions?
    radius_rows = []
    for catchment, anchor in [(800, 400), (1000, 500), (1500, 750)]:
        alt = features(con, catchment, anchor)
        alt["rank"] = score(alt).argsort().argsort()
        alt["rank"] = len(alt) - alt["rank"]
        ranks = alt.set_index("lsoa_code")["rank"]
        radius_rows.append(ranks.loc[picks.lsoa_code].rename(f"rank_{catchment}m"))
    radius = pd.concat(radius_rows, axis=1)

    # And different weights, or counting every pharmacy as a competitor?
    codes = list(picks.lsoa_code)
    ranked = lambda frame, w: pd.Series(score(frame, w), index=frame.lsoa_code).rank(ascending=False, method="min").astype(int)
    scenarios = pd.DataFrame({name: ranked(df, w).loc[codes] for name, w in SCENARIOS.items()})
    scenarios["all pharmacies count"] = ranked(features(con, pharmacies=True), WEIGHTS).loc[codes]
    scenarios.insert(0, "lsoa_name", picks.lsoa_name.values)
    scenarios.to_csv(ROOT / "outputs" / "weight_scenarios.csv", index_label="lsoa_code")
    print(scenarios.to_string())
    print("competitor shops:", con.execute("SELECT count(*) FROM competitor_shops").fetchone()[0])

    out = ROOT / "outputs"
    df.sort_values(["score", "lsoa_code"], ascending=[False, True]).to_csv(out / "all_areas.csv", index=False, float_format="%.4f")
    picks = picks.merge(radius, left_on="lsoa_code", right_index=True)
    picks.to_csv(out / "shortlist.csv", index=False, float_format="%.4f")
    build_workbook(df, out / "scorecard.xlsx")

    fig, ax = plt.subplots(figsize=(10, 8))
    dots = ax.scatter(df.longitude, df.latitude, c=df.score, s=14, cmap="viridis")
    for i, p in enumerate(picks.itertuples(), 1):
        ax.scatter(p.longitude, p.latitude, s=190, facecolor="white", edgecolor="black", zorder=3)
        ax.annotate(str(i), (p.longitude, p.latitude), ha="center", va="center", fontsize=8, zorder=4)
    ax.set_aspect(1 / 0.595)
    ax.set_title("Greater Manchester screening score, with the 10 shortlisted areas")
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    fig.colorbar(dots, ax=ax, label="Score (0 to 100)", shrink=0.8)
    fig.tight_layout()
    fig.savefig(ROOT / "images" / "score_map.png", dpi=150)

    print(len(df), "areas")
    print(picks[["lsoa_name", "catchment_population", "income_deprivation", "grocery_stores", "competitors",
                 "score", "rank", "top50_share", "rank_800m", "rank_1000m", "rank_1500m"]].to_string(index=False))
    print(df[["catchment_population", "income_deprivation", "grocery_stores", "competitors"]].median())


if __name__ == "__main__":
    main()
