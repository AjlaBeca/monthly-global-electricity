"""Checks on the rules in the Project Plan, run against the real dataset.

Run from the project root with: python -m pytest
"""

import pytest

from dashboard.config import SOURCES
from dashboard.data import preprocess


@pytest.fixture(scope="module")
def countries():
    return preprocess.load_countries()


@pytest.fixture(scope="module")
def monthly(countries):
    return preprocess.build_monthly_mix(countries)


@pytest.fixture(scope="module")
def annual(countries):
    return preprocess.build_annual(countries)


def test_regional_aggregates_are_removed(annual):
    assert not {"World", "EU", "G20", "Asia", "Europe"} & set(annual["country"])


def test_mix_contains_only_configured_sources(monthly):
    assert set(monthly["source"]) == set(SOURCES)


def test_mix_adds_up_to_total_generation(monthly, annual):
    """No double counting: individual sources must sum to Total generation."""
    mix = monthly.groupby(["country", "year"])["generation_twh"].sum().rename("mix")
    joined = annual.set_index(["country", "year"]).join(mix)
    error_pct = (joined["mix"] - joined["generation_twh"]).abs() / joined["generation_twh"] * 100
    assert error_pct.max() < 1


def test_shares_are_recomputed_from_annual_totals(annual):
    row = annual[(annual["country"] == "Austria") & (annual["year"] == 2023)].iloc[0]
    assert row["renewable_share"] == pytest.approx(row["renewables_twh"] / row["generation_twh"] * 100)
    assert row["emissions_intensity"] == pytest.approx(row["emissions_mt"] / row["generation_twh"] * 1000)


def test_share_stays_in_valid_range(annual):
    assert annual["renewable_share"].between(0, 100.5).all()


def test_countries_without_renewables_rows_are_kept(annual):
    """Oman, Kuwait and Qatar often lack a Renewables row. They must not drop out."""
    gulf = annual[annual["country"].isin(["Oman", "Kuwait", "Qatar"]) & (annual["year"] == 2023)]
    assert len(gulf) == 3
    assert not gulf["renewable_share"].isna().any()


def test_partial_years_are_not_complete(annual):
    assert not annual.loc[annual["year"] == 2026, "is_complete"].any()
    ukraine = annual[(annual["country"] == "Ukraine") & (annual["year"] == 2022)].iloc[0]
    assert not ukraine["is_complete"]


def test_one_row_per_country_year(annual):
    assert not annual.duplicated(["country", "year"]).any()
