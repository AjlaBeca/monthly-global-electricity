"""Page structure: headline, one row of filters, and the board of views."""

from dash import dcc, html

from dashboard.config import (
    ALL_CONTINENTS,
    DEFAULT_COUNTRY,
    DEFAULT_METRIC,
    METRICS,
    SOURCES,
    SOURCE_COLORS,
)
from dashboard.data import store
from dashboard.views import VIEWS

CHART_CONFIG = {
    "displaylogo": False,
    "displayModeBar": "hover",
    "modeBarButtonsToRemove": ["select2d", "lasso2d", "autoScale2d"],
}


def build_layout() -> html.Div:
    return html.Div(
        className="page",
        children=[
            html.Header(
                className="masthead",
                children=[
                    html.Div(
                        className="masthead-top",
                        children=[
                            html.P("Monthly Global Electricity", className="project-name"),
                            html.A(
                                "Data: Ember, Monthly Electricity Data",
                                href="https://ember-energy.org/data/monthly-electricity-data/",
                                target="_blank",
                                rel="noopener",
                                className="credit",
                            ),
                        ],
                    ),
                    html.H1(id="headline", className="headline"),
                    html.P(id="headline-detail", className="headline-detail"),
                ],
            ),
            _filters(),
            html.Main(className="board", children=[_panel(view) for view in VIEWS]),
            dcc.Store(id="rail-scroll"),
        ],
    )


def _filters() -> html.Section:
    years = store.all_years()
    complete = store.complete_years()
    partial = store.partial_years()
    marks = {year: {"label": f"{year} so far" if year in partial else str(year)} for year in years}
    return html.Section(
        className="controls",
        **{"aria-label": "Filters"},
        children=[
            html.Div(
                className="filter-row",
                children=[
                    _field(
                        "Country",
                        dcc.Dropdown(store.countries(), DEFAULT_COUNTRY, id="filter-country", clearable=False),
                        "field-country",
                    ),
                    _field(
                        "Continent",
                        dcc.Dropdown(
                            [ALL_CONTINENTS, *store.continents()],
                            ALL_CONTINENTS,
                            id="filter-continent",
                            clearable=False,
                            searchable=False,
                        ),
                    ),
                    _field(
                        "Compare countries in",
                        dcc.Dropdown(
                            complete[::-1],
                            complete[-1],
                            id="filter-compare-year",
                            clearable=False,
                            searchable=False,
                        ),
                        "field-short",
                    ),
                    _field(
                        "Rank by",
                        dcc.Dropdown(
                            [{"label": m["label"], "value": key} for key, m in METRICS.items()],
                            DEFAULT_METRIC,
                            id="filter-metric",
                            clearable=False,
                            searchable=False,
                        ),
                    ),
                    _field(
                        "Years shown for the selected country",
                        dcc.RangeSlider(
                            min=years[0],
                            max=years[-1],
                            step=1,
                            value=[years[0], years[-1]],
                            marks=marks,
                            allowCross=False,
                            id="filter-years",
                        ),
                        "field-years",
                    ),
                ],
            ),
            # This is the shared legend: one place to read and toggle source colours.
            dcc.Checklist(
                id="filter-sources",
                className="source-legend",
                options=[
                    {
                        "label": html.Span(
                            [
                                html.Span(className="swatch", style={"backgroundColor": SOURCE_COLORS[source]}),
                                source,
                            ],
                            className="source-label",
                        ),
                        "value": source,
                    }
                    for source in SOURCES
                ],
                value=SOURCES,
            ),
        ],
    )


def _field(label: str, control, extra_class: str = "") -> html.Div:
    return html.Div(
        className=f"field {extra_class}".strip(),
        children=[html.Label(label, className="field-label"), control],
    )


def _panel(view) -> html.Section:
    return html.Section(
        className=f"panel slot-{view.slot}",
        children=[
            html.H2(id=f"title-{view.id}", className="panel-title"),
            html.Div(
                id=f"body-{view.id}",
                className="panel-body panel-body-scroll" if view.scrolls else "panel-body",
                children=dcc.Graph(
                    id=f"graph-{view.id}",
                    config=CHART_CONFIG,
                    responsive=True,
                    className="chart-natural" if view.scrolls else "chart-fill",
                ),
            ),
        ],
    )
