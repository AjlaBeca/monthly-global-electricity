# Monthly Global Electricity

Interactive dashboard for 186.868 Visual Data Science (2026W), by Ajla Beca and Francisco García Barrada.
It shows how electricity mixes are changing, which countries lead the transition, how renewables relate
to emissions, and how generation varies during the year. Data: [Ember Monthly Electricity Data](https://ember-energy.org/data/monthly-electricity-data/).

## Run it

Requires [uv](https://docs.astral.sh/uv/). From the project folder, in any terminal:

```bash
uv run run.py
```

Then open http://127.0.0.1:8050, and press Ctrl+C in the terminal to stop it. The first run installs
Python 3.11 if needed, creates `.venv/` with the exact versions in `uv.lock`, and builds the processed
data.

Add `--debug` to reload on code changes. Run the data checks with `uv run pytest`, and add a package with
`uv add <package>`. If the project folder syncs through a cloud service such as OneDrive, exclude `.venv/`
from syncing if the service allows it, or keep the clone outside the synced folder.

## Project structure

```
Project/
├── README.md
├── pyproject.toml              Packages the project needs
├── uv.lock                     Exact versions, managed by uv
├── run.py                      Starts the dashboard
├── data/
│   ├── raw/                    Ember CSV, never edited by hand
│   └── processed/              Generated tables (not in git)
├── dashboard/
│   ├── app.py                  Creates the Dash app
│   ├── config.py               Paths, scope, colours, metrics
│   ├── theme.py                Shared Plotly styling
│   ├── layout.py               Headline, filters, board
│   ├── callbacks.py            Filters and linking between views
│   ├── data/
│   │   ├── preprocess.py       Raw CSV to processed tables
│   │   └── store.py            Queries that views call
│   ├── views/
│   │   ├── __init__.py         List of views on the board
│   │   ├── base.py             The View and Filters contract
│   │   ├── _example_view.py    Copy this to add a chart
│   │   ├── ranking.py          V2, RQ2
│   │   ├── mix_over_time.py    V1, RQ1
│   │   ├── renewables_vs_intensity.py  V3, RQ3
│   │   └── seasonality.py      V4, RQ4
│   └── assets/                 CSS and browser scripts, loaded automatically
├── docs/
│   ├── data-notes.md           Data quirks and how they are handled
│   └── design-notes.md         Layout and colour decisions
├── notebooks/                  Exploration, not used by the app
└── tests/                      Checks on the preprocessing rules
```

## Add a visualization

1. Copy `dashboard/views/_example_view.py` to a new file, such as `views/yoy_change.py`.
2. Write its `render` function. It receives the current filters and returns a Plotly figure.
3. Import the module in `dashboard/views/__init__.py` and add its `VIEW` to `VIEWS`.

The panel, its filters and its title are wired automatically. To make clicks select a country, set
`selects_country=True` and put the country name first in the point's `customdata`.

New charts use `slot="auto"`, which adds a full-width row below the first screen. To fit one on the first
screen, add a slot in `dashboard/assets/style.css`.

## Add a filter

Add the control in `layout.py`, its value to `Filters` in `views/base.py`, and its input to `FILTER_INPUTS`
and `_filters` in `callbacks.py`, in the same position.

## Differences from the Project Plan

| Plan | Now | Why |
|---|---|---|
| 2 × 2 grid | Tall ranking on the left, mix chart across the top, scatter and seasonal chart below | Over 80 countries cannot fit in a quarter of the screen, and the full list now works as the country navigator |
| One year range | Year range for the selected country, plus a single comparison year | V2 and V3 must use the same single year, and V1 and V4 need a range |
| Legend in each chart | One shared source legend above the charts | It hides a source in V1 and V4 together |
| 9 sources | 8, with other renewables folded into bioenergy | It is under 1% of renewable generation, and 8 colours is the practical limit |
| 88 areas | 88 countries plus 11 regional aggregates (99 areas) | Measured from the CSV. Update this figure in the report |
