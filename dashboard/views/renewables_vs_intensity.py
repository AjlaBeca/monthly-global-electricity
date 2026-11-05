"""V3, scatter: do higher renewable shares go with lower emissions intensity (RQ3)?"""

import plotly.graph_objects as go

from dashboard.config import CONTINENT_STYLES, INK, SURFACE
from dashboard.data import store
from dashboard.theme import empty_figure
from dashboard.views.base import Filters, View

LARGEST_BUBBLE_PX = 44
SMALLEST_BUBBLE_PX = 7


def render(filters: Filters) -> go.Figure:
    peers = store.comparison(filters.compare_year, filters.continent)
    if peers.empty:
        return empty_figure(f"No complete data for {filters.compare_year}.")

    size_ref = 2 * peers["generation_twh"].max() / LARGEST_BUBBLE_PX**2
    figure = go.Figure()
    for continent, style in CONTINENT_STYLES.items():
        rows = peers[peers["continent"] == continent]
        if rows.empty:
            continue
        figure.add_scatter(
            x=rows["renewable_share"],
            y=rows["emissions_intensity"],
            name=continent,
            mode="markers",
            marker=dict(
                color=style["color"],
                symbol=style["symbol"],
                size=rows["generation_twh"],
                sizemode="area",
                sizeref=size_ref,
                sizemin=SMALLEST_BUBBLE_PX,
                opacity=0.82,
                line=dict(color=SURFACE, width=1),
            ),
            customdata=rows[["country", "generation_twh"]].to_numpy(),
            hovertemplate=(
                "<b>%{customdata[0]}</b><br>"
                "Renewable share: %{x:.1f}%<br>"
                "Emissions intensity: %{y:.0f} gCO₂e/kWh<br>"
                "Generation: %{customdata[1]:,.1f} TWh<extra></extra>"
            ),
        )
    _mark_selected(figure, peers, filters.country, size_ref)
    figure.update_layout(
        showlegend=True,
        legend=dict(orientation="h", x=0, y=1.0, yanchor="bottom", font=dict(size=12), itemsizing="constant"),
        margin=dict(l=8, r=16, t=32, b=8),
        hovermode="closest",
        hoverdistance=24,
        dragmode="zoom",
        uirevision=f"{filters.compare_year}-{filters.continent}",
    )
    figure.update_xaxes(title_text="Renewable share of generation (%)", range=[-3, 103])
    figure.update_yaxes(title_text="gCO₂e per kWh", rangemode="tozero")
    return figure


def _mark_selected(figure: go.Figure, peers, country: str, size_ref: float) -> None:
    row = peers[peers["country"] == country]
    if row.empty:
        return
    figure.add_scatter(
        x=row["renewable_share"],
        y=row["emissions_intensity"],
        mode="markers+text",
        text=row["country"],
        textposition="top center",
        # The halo keeps the name readable when it falls on other points.
        textfont=dict(
            size=13,
            color=INK,
            weight=600,
            shadow=f"1px 1px 2px {SURFACE}, -1px -1px 2px {SURFACE}, 1px -1px 2px {SURFACE}, -1px 1px 2px {SURFACE}",
        ),
        marker=dict(
            color="rgba(0,0,0,0)",
            size=row["generation_twh"],
            sizemode="area",
            sizeref=size_ref,
            sizemin=SMALLEST_BUBBLE_PX + 3,
            line=dict(color=INK, width=2),
        ),
        hoverinfo="skip",
        showlegend=False,
    )


VIEW = View(
    id="renewables-vs-intensity",
    title=lambda f: f"Renewables and emissions intensity, {f.compare_year} (bubble area: generation)",
    render=render,
    slot="left",
    selects_country=True,
    question="RQ3",
)
