# Data notes

What the raw file contains, and how `dashboard/data/preprocess.py` handles it. Figures come from
`release_generation_monthly_global.csv` (181,459 rows, 23 columns, December 1998 to September 2026).

## Findings that affect the analysis

| Finding | Handling |
|---|---|
| 99 areas: 88 countries and 11 regional aggregates (World, EU, G20 and others) | Keep rows where `Area type` is `Country or economy` |
| `Net imports` is flagged as non-aggregated, but it is not generation and can be negative | Excluded from the mix by name, along with `Demand` |
| Individual sources sum to `Total generation` (largest gap in 2023: 0.11%) | Stacking is safe. A test checks this for every country and year |
| A month with no generation from a source often has no row at all | Treated as zero, never as a missing average |
| Oman, Kuwait and Qatar lack most `Renewables` rows | Filled with zero, so they stay in the comparison |
| Other renewables are under 1% of renewable generation (2025) | Folded into bioenergy, for 8 colours |
| Annual emissions from sources can differ from the total row (largest gap in 2023: about 5%) | Annual metrics use the `Total generation` row |

## Coverage

| Year | Countries with all 12 months |
|---|---|
| 2019 | 83 |
| 2020 | 85 |
| 2021 | 85 |
| 2022 | 86 |
| 2023 | 87 |
| 2024 | 87 |
| 2025 | 83 |
| 2026 | 0 (data ends between March and September, depending on the country) |

Specific cases: Ukraine stops in September 2022. Colombia and El Salvador have no 2026 data. The Dominican
Republic starts in late 2022.

## Rules

- **Scope:** 2019 onwards.
- **Fair comparison:** the ranking and scatter include only countries with all 12 months of the selected
  year, so 2026 is not offered as a comparison year.
- **Annual metrics:** recomputed from annual totals, never by averaging monthly values.
  - Renewable share = renewable TWh / total TWh × 100
  - Emissions intensity = total MtCO₂e / total TWh × 1000 (gives gCO₂e per kWh)
- **Seasonal profile:** average across complete years only. Including a partial year would bias the
  months it covers.
- **Mix over time:** shows partial years, shaded and labelled.

## Open questions

- Should very small systems such as Iceland stay in the ranking, or should there be a minimum generation?
- Should the regional aggregates (World, EU) be selectable as reference lines?
