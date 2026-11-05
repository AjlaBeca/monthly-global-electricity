"""Starting point for a new visualization. It is not registered, so it does not appear.

1. Copy this file and rename it, for example views/yoy_change.py.
2. In views/__init__.py, import the new module and add its VIEW to VIEWS.

The layout and callbacks pick it up from there. With slot="auto" the panel gets a
full-width row below the first screen, and the page starts to scroll.
"""

import plotly.graph_objects as go

from dashboard.config import SOURCE_COLORS
from dashboard.data import store
from dashboard.theme import empty_figure
from dashboard.views.base import Filters, View


def render(filters: Filters) -> go.Figure:
    mix = store.monthly_mix(filters.country, filters.year_range, filters.sources)
    if mix.empty:
        return empty_figure(f"No data for {filters.country} in these years.")

    figure = go.Figure()
    for source in mix.columns:
        figure.add_scatter(
            x=mix.index,
            y=mix[source],
            name=source,
            line=dict(color=SOURCE_COLORS[source], width=2),
        )
    figure.update_layout(hovermode="x unified")
    return figure


VIEW = View(
    id="example",
    title=lambda filters: f"{filters.country}: example chart",
    render=render,
    slot="auto",
)
