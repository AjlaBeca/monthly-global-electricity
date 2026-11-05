"""Shared constants: paths, analysis scope, sources, colours and metrics.

Every view reads colours from here, so a source or continent keeps one colour
across the whole dashboard. Palettes were checked with the dataviz validator on
the chart surface below (see docs/design-notes.md). Re-validate if you edit them.
"""

from pathlib import Path

# Paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_CSV = PROJECT_ROOT / "data" / "raw" / "release_generation_monthly_global.csv"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
MONTHLY_PARQUET = PROCESSED_DIR / "monthly_mix.parquet"
ANNUAL_PARQUET = PROCESSED_DIR / "annual_country.parquet"

# Analysis scope (Project Plan, section 4)
FIRST_YEAR = 2019
MONTHS_IN_COMPLETE_YEAR = 12
DEFAULT_COUNTRY = "Austria"

# Electricity sources, in stacking order (bottom to top).
# "Other renewables" is under 1% of renewable generation, so it folds into
# bioenergy. That keeps the chart at 8 colours, the most a reader can separate.
SOURCE_COLORS = {
    "Coal": "#843322",
    "Gas": "#ef9a3a",
    "Other fossil": "#b5533c",
    "Nuclear": "#7a5cc4",
    "Bioenergy and other": "#3d9a4f",
    "Hydro": "#1f5fb8",
    "Wind": "#35b5c9",
    "Solar": "#d8a800",
}
SOURCES = list(SOURCE_COLORS)
SOURCE_RENAMES = {"Bioenergy": "Bioenergy and other", "Other renewables": "Bioenergy and other"}
# Net imports is flagged as non-aggregated, but it is not generation.
EXCLUDED_FROM_MIX = {"Net imports", "Demand"}

# Continents use colour and marker shape, because six hues cannot stay fully
# separable for colour-blind readers when any two points can sit side by side.
CONTINENT_STYLES = {
    "Africa": {"color": "#d39a00", "symbol": "triangle-down"},
    "Asia": {"color": "#8a3b22", "symbol": "square"},
    "Europe": {"color": "#2f4fa8", "symbol": "circle"},
    "North America": {"color": "#e070a8", "symbol": "diamond"},
    "Oceania": {"color": "#45b4dc", "symbol": "triangle-up"},
    "South America": {"color": "#4f8a2c", "symbol": "hexagon"},
}
ALL_CONTINENTS = "All continents"

# Metrics the ranking can sort by. Leaders always appear at the top.
METRICS = {
    "renewable_share": {
        "label": "Renewable share",
        "unit": "% of generation",
        "ascending": False,
        "format": "{:.1f}%",
    },
    "emissions_intensity": {
        "label": "Emissions intensity",
        "unit": "gCO₂e per kWh",
        "ascending": True,
        "format": "{:.0f} g",
    },
}
DEFAULT_METRIC = "renewable_share"

# Interface colours. Keep in sync with :root in assets/style.css.
SURFACE = "#F8FAF7"
INK = "#17313A"
INK_MUTED = "#4C636B"
HAIRLINE = "#DDE4DE"
BAR_NEUTRAL = "#9DB0A6"
PARTIAL_YEAR_SHADE = "#E9EEEA"
FONT_FAMILY = "Barlow, 'Helvetica Neue', Arial, sans-serif"
