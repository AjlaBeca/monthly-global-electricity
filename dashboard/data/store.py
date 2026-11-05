"""Read-only access to the processed tables, plus the queries views share."""

from functools import lru_cache

import pandas as pd

from dashboard.config import ALL_CONTINENTS, ANNUAL_PARQUET, MONTHLY_PARQUET
from dashboard.data import preprocess


@lru_cache(maxsize=1)
def monthly() -> pd.DataFrame:
    return _read(MONTHLY_PARQUET)


@lru_cache(maxsize=1)
def annual() -> pd.DataFrame:
    return _read(ANNUAL_PARQUET)


def _read(path) -> pd.DataFrame:
    # Processed tables are not in git, so a fresh copy builds them on first use.
    if not path.exists():
        preprocess.main()
    return pd.read_parquet(path)


def countries() -> list[str]:
    return sorted(annual()["country"].unique())


def continents() -> list[str]:
    return sorted(annual()["continent"].unique())


def all_years() -> list[int]:
    return sorted(int(year) for year in annual()["year"].unique())


def complete_years() -> list[int]:
    """Years in which at least one country has all 12 months."""
    table = annual()
    return sorted(int(year) for year in table.loc[table["is_complete"], "year"].unique())


def partial_years() -> list[int]:
    return sorted(set(all_years()) - set(complete_years()))


def monthly_mix(country: str, years: tuple[int, int], sources: list[str]) -> pd.DataFrame:
    """Months as rows, sources as columns. A missing row means zero generation."""
    table = monthly()
    rows = table[
        (table["country"] == country)
        & table["year"].between(*years)
        & table["source"].isin(sources)
    ]
    wide = rows.pivot_table(index="date", columns="source", values="generation_twh", aggfunc="sum")
    return wide.fillna(0.0)


def comparison(year: int, continent: str = ALL_CONTINENTS) -> pd.DataFrame:
    """One row per country with all 12 months of `year`, so countries compare fairly."""
    table = annual()
    rows = table[(table["year"] == year) & table["is_complete"]]
    if continent != ALL_CONTINENTS:
        rows = rows[rows["continent"] == continent]
    return rows


def seasonal_profile(country: str, years: tuple[int, int], sources: list[str]) -> pd.DataFrame:
    """Average generation per calendar month, with sources as columns.

    Uses complete years only: including January to September of a partial year
    would skew those months against the rest. Totals are divided by the number
    of years rather than averaged by row, because a source with no generation
    in a month has no row at all.
    """
    table = annual()
    usable = table[
        (table["country"] == country) & table["is_complete"] & table["year"].between(*years)
    ]["year"]
    if usable.empty:
        return pd.DataFrame()
    rows = monthly()
    rows = rows[
        (rows["country"] == country) & rows["year"].isin(usable) & rows["source"].isin(sources)
    ]
    totals = rows.pivot_table(index="month", columns="source", values="generation_twh", aggfunc="sum")
    return totals.fillna(0.0) / len(usable)


def country_summary(country: str, year: int, metric: str) -> dict | None:
    """Figures for the headline sentence, or None without a complete `year`."""
    peers = comparison(year)
    row = peers[peers["country"] == country]
    if row.empty:
        return None
    ascending = metric == "emissions_intensity"
    ranks = peers[metric].rank(ascending=ascending, method="min").astype(int)
    return {
        "renewable_share": float(row["renewable_share"].iloc[0]),
        "emissions_intensity": float(row["emissions_intensity"].iloc[0]),
        "rank": int(ranks.loc[row.index[0]]),
        "peers": len(peers),
    }


def latest_complete_year(country: str) -> int | None:
    table = annual()
    years = table[(table["country"] == country) & table["is_complete"]]["year"]
    return int(years.max()) if not years.empty else None
