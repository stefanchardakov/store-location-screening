"""Scoring, sensitivity testing and shortlist selection."""
import numpy as np
import pandas as pd

FACTORS = ["catchment_population", "income_deprivation", "grocery_stores", "competitors"]
WEIGHTS = np.array([0.35, 0.25, 0.25, 0.15])


def percentiles(df):
    """Rank each factor from 0 to 1 so that different units can be added."""
    values = df[FACTORS].copy()
    values["competitors"] *= -1  # fewer competitors is better
    return values.rank(pct=True).to_numpy()


def score(df, weights=WEIGHTS):
    weights = np.asarray(weights, dtype=float)
    return percentiles(df) @ (weights / weights.sum()) * 100


def top_share(df, n=50, draws=5000, seed=42):
    """Share of random weightings in which each area ranks in the top n."""
    rng = np.random.default_rng(seed)
    scores = percentiles(df) @ rng.dirichlet(np.ones(len(FACTORS)), size=draws).T
    cut = np.sort(scores, axis=0)[-n]
    return (scores >= cut).mean(axis=1)


def metres(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(np.radians, (lat1, lon1, lat2, lon2))
    a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
    return 2 * 6371000 * np.arcsin(np.sqrt(a))


def shortlist(df, n=10, spacing=2000):
    """Highest scores first, skipping any area close to one already chosen."""
    chosen = []
    for row in df.sort_values(["score", "lsoa_code"], ascending=[False, True]).itertuples():
        if all(metres(row.latitude, row.longitude, c.latitude, c.longitude) >= spacing for c in chosen):
            chosen.append(row)
        if len(chosen) == n:
            break
    return df.loc[[c.Index for c in chosen]]
