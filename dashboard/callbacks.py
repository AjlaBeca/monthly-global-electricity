"""Callbacks, generated from the view registry. New views need no code here."""

from dash import ClientsideFunction, Input, Output, callback, clientside_callback, ctx, no_update

from dashboard.config import METRICS
from dashboard.data import store
from dashboard.views import VIEWS
from dashboard.views.base import Filters, View

FILTER_INPUTS = [
    Input("filter-country", "value"),
    Input("filter-years", "value"),
    Input("filter-compare-year", "value"),
    Input("filter-continent", "value"),
    Input("filter-metric", "value"),
    Input("filter-sources", "value"),
]

# Countries that read better with an article at the start of a sentence.
TAKES_THE = {"Dominican Republic", "Netherlands", "United Kingdom", "United States"}


def _filters(country, years, compare_year, continent, metric, sources) -> Filters:
    return Filters(
        country=country,
        year_range=(int(years[0]), int(years[1])),
        compare_year=int(compare_year),
        continent=continent,
        metric=metric,
        sources=sources or [],
    )


def _register_view(view: View) -> None:
    @callback(
        Output(f"graph-{view.id}", "figure"),
        Output(f"title-{view.id}", "children"),
        Output(f"graph-{view.id}", "style"),
        *FILTER_INPUTS,
    )
    def update(*values):
        filters = _filters(*values)
        figure = view.render(filters)
        # A responsive chart takes its size from CSS, so a scrolling chart's
        # height has to be set on the element, not only on the figure.
        style = {"height": figure.layout.height or "100%"} if view.scrolls else {"height": "100%"}
        return figure, view.title(filters), style


def _headline(country: str, year: int, metric: str) -> tuple[str, str]:
    subject = f"The {country}" if country in TAKES_THE else country
    summary = store.country_summary(country, year, metric)
    if summary is None:
        latest = store.latest_complete_year(country)
        hint = f"Its latest complete year is {latest}." if latest else "It has no complete year yet."
        return f"{subject} has no complete data for {year}.", hint
    return (
        f"{subject} made {summary['renewable_share']:.0f}% of its electricity from renewables in {year}, "
        f"at {summary['emissions_intensity']:.0f} gCO₂e per kWh.",
        f"Rank {summary['rank']} of {summary['peers']} countries by {METRICS[metric]['label'].lower()}, "
        f"counting countries with all 12 months of {year}.",
    )


def register_callbacks() -> None:
    for view in VIEWS:
        _register_view(view)

    @callback(
        Output("headline", "children"),
        Output("headline-detail", "children"),
        Input("filter-country", "value"),
        Input("filter-compare-year", "value"),
        Input("filter-metric", "value"),
    )
    def update_headline(country, compare_year, metric):
        return _headline(country, int(compare_year), metric)

    selecting_views = [view for view in VIEWS if view.selects_country]

    @callback(
        Output("filter-country", "value"),
        *[Input(f"graph-{view.id}", "clickData") for view in selecting_views],
        prevent_initial_call=True,
    )
    def select_country_from_click(*_clicks):
        click = ctx.triggered[0]["value"] if ctx.triggered else None
        if not click or not click.get("points"):
            return no_update
        customdata = click["points"][0].get("customdata")
        if customdata is None:
            return no_update
        return customdata[0] if isinstance(customdata, list) else customdata

    # Keeps the selected country visible when it changes from another control.
    clientside_callback(
        ClientsideFunction(namespace="grid", function_name="scrollRailToSelected"),
        Output("rail-scroll", "data"),
        Input("graph-ranking", "figure"),
    )
