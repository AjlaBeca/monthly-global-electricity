"""V4, lines: how generation from each source moves through the year (RQ4)."""

import calendar

import plotly.graph_objects as go

from dashboard.config import SOURCES, SOURCE_COLORS
from dashboard.data import store
from dashboard.theme import add_sorted_source_hover, empty_figure
from dashboard.views.base import Filters, View


def render(filters: Filters) -> go.Figure:
    if not filters.sources:
        return empty_figure("Select at least one source in the legend above.")
    profile = store.seasonal_profile(filters.country, filters.year_range, filters.sources)
    if profile.empty:
        return empty_figure(f"{filters.country} has no complete year in this range. Widen the year range.")

    figure = go.Figure()
    shown = [s for s in SOURCES if s in profile.columns and profile[s].sum() > 0]
    months = [calendar.month_abbr[month] for month in profile.index]
    for source in shown:
        figure.add_scatter(
            x=months,
            y=profile[source],
            name=source,
            mode="lines",
            line=dict(color=SOURCE_COLORS[source], width=2),
            hoverinfo="skip",
        )
    add_sorted_source_hover(figure, months, profile[shown], y=profile[shown].max(axis=1))
    figure.update_layout(hovermode="x unified", dragmode=False)
    figure.update_xaxes(showgrid=False, fixedrange=True)
    figure.update_yaxes(title_text="Average TWh", rangemode="tozero", fixedrange=True)
    return figure


VIEW = View(
    id="seasonality",
    title=lambda f: f"{f.country}: average month, complete years only",
    render=render,
    slot="right",
    question="RQ4",
)
