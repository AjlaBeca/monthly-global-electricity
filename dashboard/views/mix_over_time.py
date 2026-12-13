"""V1, stacked area: how a country's electricity mix changed over time (RQ1)."""

import pandas as pd
import plotly.graph_objects as go

from dashboard.config import INK_MUTED, PARTIAL_YEAR_SHADE, SOURCES, SOURCE_COLORS
from dashboard.data import store
from dashboard.theme import add_sorted_source_hover, empty_figure
from dashboard.views.base import Filters, View


def render(filters: Filters) -> go.Figure:
    if not filters.sources:
        return empty_figure("Select at least one source in the legend above.")
    mix = store.monthly_mix(filters.country, filters.year_range, filters.sources)
    if mix.empty:
        return empty_figure(f"No monthly data for {filters.country} in these years. Widen the year range.")

    figure = go.Figure()
    _shade_partial_year(figure, mix)
    shown = [s for s in SOURCES if s in mix.columns and mix[s].sum() > 0]
    for source in shown:
        figure.add_scatter(
            x=mix.index,
            y=mix[source],
            name=source,
            mode="lines",
            stackgroup="mix",
            line=dict(color=SOURCE_COLORS[source], width=0.5),
            fillcolor=SOURCE_COLORS[source],
            hoverinfo="skip",
        )
    add_sorted_source_hover(figure, mix.index, mix[shown], y=mix[shown].sum(axis=1))
    figure.update_layout(
        hovermode="x unified",
        dragmode="zoom",
        uirevision=f"{filters.country}-{filters.year_range}",
    )
    figure.update_xaxes(showgrid=False, hoverformat="%B %Y")
    figure.update_yaxes(title_text="TWh per month", rangemode="tozero")
    return figure


def _shade_partial_year(figure: go.Figure, mix: pd.DataFrame) -> None:
    for year in store.partial_years():
        months = mix.index[mix.index.year == year]
        if len(months) == 0:
            continue
        figure.add_vrect(
            x0=months.min(),
            x1=months.max(),
            fillcolor=PARTIAL_YEAR_SHADE,
            line_width=0,
            layer="below",
            annotation_text=f"{year} so far",
            annotation_position="top left",
            annotation_font=dict(size=12, color=INK_MUTED),
        )


VIEW = View(
    id="mix-over-time",
    title=lambda f: f"{f.country}: monthly generation by source",
    render=render,
    slot="wide",
    question="RQ1",
)
