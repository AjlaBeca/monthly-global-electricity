"""Turn the raw Ember CSV into the two tables the dashboard reads.

Run from the project root:

    python -m dashboard.data.preprocess

Outputs, in data/processed/:
    monthly_mix.parquet     one row per country, month and individual source
    annual_country.parquet  one row per country and year, with recomputed metrics

Decisions and the data quirks behind them are in docs/data-notes.md.
"""

import pandas as pd

from dashboard.config import (
    ANNUAL_PARQUET,
    EXCLUDED_FROM_MIX,
    FIRST_YEAR,
    MONTHLY_PARQUET,
    MONTHS_IN_COMPLETE_YEAR,
    PROCESSED_DIR,
    RAW_CSV,
    SOURCE_RENAMES,
)

COLUMNS = {
    "Area": "country",
    "ISO 3 code": "iso3",
    "Date": "date",
    "Area type": "area_type",
    "Continent": "continent",
    "Electricity source": "source",
    "Is aggregated source": "is_aggregate",
    "Generation (TWh)": "generation_twh",
    "Emissions (MtCO2e)": "emissions_mt",
}


def load_countries(path=RAW_CSV) -> pd.DataFrame:
    """Read the raw CSV, keeping countries only, from FIRST_YEAR onwards."""
    raw = pd.read_csv(path, usecols=list(COLUMNS), parse_dates=["Date"]).rename(columns=COLUMNS)
    countries = raw[(raw["area_type"] == "Country or economy") & (raw["date"].dt.year >= FIRST_YEAR)]
    return countries.drop(columns="area_type").assign(
        year=lambda d: d["date"].dt.year,
        month=lambda d: d["date"].dt.month,
    )


def build_monthly_mix(countries: pd.DataFrame) -> pd.DataFrame:
    """Individual sources only, so stacking them never double-counts."""
    is_individual = ~countries["is_aggregate"] & ~countries["source"].isin(EXCLUDED_FROM_MIX)
    mix = countries[is_individual].assign(source=lambda d: d["source"].replace(SOURCE_RENAMES))
    keys = ["country", "date", "year", "month", "source"]
    return mix.groupby(keys, as_index=False)[["generation_twh", "emissions_mt"]].sum()


def build_annual(countries: pd.DataFrame) -> pd.DataFrame:
    """Annual totals, with metrics recomputed from those totals.

    Monthly percentages and intensities are never averaged. A missing Renewables
    row means no renewable generation that month (Oman, Kuwait and Qatar have
    many), so the left join and fill keep those countries in the comparison.
    """
    keys = ["country", "iso3", "continent", "year"]
    totals = (
        countries[countries["source"] == "Total generation"]
        .groupby(keys, as_index=False)
        .agg(
            months=("date", "nunique"),
            generation_twh=("generation_twh", "sum"),
            emissions_mt=("emissions_mt", "sum"),
        )
    )
    renewables = (
        countries[countries["source"] == "Renewables"]
        .groupby(["country", "year"], as_index=False)["generation_twh"]
        .sum()
        .rename(columns={"generation_twh": "renewables_twh"})
    )
    annual = totals.merge(renewables, on=["country", "year"], how="left")
    annual["renewables_twh"] = annual["renewables_twh"].fillna(0.0)
    annual["is_complete"] = annual["months"] == MONTHS_IN_COMPLETE_YEAR
    annual["renewable_share"] = annual["renewables_twh"] / annual["generation_twh"] * 100
    # 1 MtCO2e per TWh equals 1000 gCO2e per kWh.
    annual["emissions_intensity"] = annual["emissions_mt"] / annual["generation_twh"] * 1000
    return annual


def main() -> None:
    if not RAW_CSV.exists():
        raise SystemExit(f"Raw data not found at {RAW_CSV}. Download it from Ember into data/raw/.")
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    countries = load_countries()
    monthly = build_monthly_mix(countries)
    annual = build_annual(countries)
    monthly.to_parquet(MONTHLY_PARQUET, index=False)
    annual.to_parquet(ANNUAL_PARQUET, index=False)
    print(f"{MONTHLY_PARQUET.name}: {len(monthly):,} rows")
    print(f"{ANNUAL_PARQUET.name}: {len(annual):,} rows, {annual['country'].nunique()} countries")


if __name__ == "__main__":
    main()
