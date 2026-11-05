"""V2, horizontal bars: which countries lead on the selected metric (RQ2).

Every country is listed, so the panel scrolls and works as the country navigator.
"""

import plotly.graph_objects as go

from dashboard.config import BAR_NEUTRAL, INK, METRICS
from dashboard.data import store
from dashboard.theme import empty_figure
from dashboard.views.base import Filters, View

ROW_HEIGHT = 24


def render(filters: Filters) -> go.Figure:
    peers = store.comparison(filters.compare_year, filters.continent)
    if peers.empty:
        return empty_figure(f"No complete data for {filters.compare_year}.")

    metric = METRICS[filters.metric]
    rows = peers.sort_values(filters.metric, ascending=metric["ascending"])
    values = rows[filters.metric]
    labels = [metric["format"].format(value) for value in values]
    names = rows["country"].tolist()
    highest = values.max()

    figure = go.Figure()
    # Invisible full-width bars make the whole row clickable, even for tiny values.
    figure.add_bar(
        y=names,
        x=[highest] * len(names),
        orientation="h",
        marker=dict(color="rgba(0,0,0,0)"),
        customdata=names,
        hoverinfo="none",
    )
    figure.add_bar(
        y=names,
        x=values,
        orientation="h",
        marker=dict(
            color=[INK if name == filters.country else BAR_NEUTRAL for name in names],
            cornerradius=2,
        ),
        text=labels,
        textposition="outside",
        cliponaxis=False,
        textfont=dict(size=12, color=INK),
        customdata=names,
        hovertemplate=f"<b>%{{y}}</b><br>{metric['label']}: %{{text}}<extra></extra>",
    )
    selected = names.index(filters.country) if filters.country in names else None
    figure.update_layout(
        barmode="overlay",
        bargap=0.3,
        height=ROW_HEIGHT * len(names) + 16,
        margin=dict(l=8, r=52, t=8, b=8),
        hovermode="closest",
        dragmode=False,
        # Read by the scroll callback to keep the selected country in view.
        meta=dict(selected_row=selected, row_height=ROW_HEIGHT),
    )
    figure.update_xaxes(visible=False, range=[0, highest], fixedrange=True)
    figure.update_yaxes(
        autorange="reversed",
        dtick=1,
        showgrid=False,
        linewidth=0,
        fixedrange=True,
        tickfont=dict(size=13, color=INK),
    )
    return figure


def _title(filters: Filters) -> str:
    metric = METRICS[filters.metric]
    return f"{metric['label']}, {filters.compare_year} ({metric['unit']})"


VIEW = View(
    id="ranking",
    title=_title,
    render=render,
    slot="rail",
    selects_country=True,
    scrolls=True,
    question="RQ2",
)
