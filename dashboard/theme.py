"""Plotly styling shared by every chart."""

import plotly.graph_objects as go
import plotly.io as pio

from dashboard.config import FONT_FAMILY, HAIRLINE, INK, INK_MUTED, SURFACE

_AXIS = dict(
    gridcolor=HAIRLINE,
    gridwidth=1,
    linecolor=HAIRLINE,
    zeroline=False,
    ticks="",
    tickfont=dict(size=12, color=INK_MUTED),
    title=dict(font=dict(size=12, color=INK_MUTED), standoff=8),
    automargin=True,
)

pio.templates["grid_panel"] = go.layout.Template(
    layout=dict(
        font=dict(family=FONT_FAMILY, size=13, color=INK),
        paper_bgcolor=SURFACE,
        plot_bgcolor=SURFACE,
        margin=dict(l=8, r=16, t=8, b=8),
        xaxis=_AXIS,
        yaxis=_AXIS,
        hoverlabel=dict(
            bgcolor=SURFACE,
            bordercolor=HAIRLINE,
            font=dict(family=FONT_FAMILY, size=13, color=INK),
        ),
        showlegend=False,
    )
)
pio.templates.default = "grid_panel"


def empty_figure(message: str) -> go.Figure:
    """Shown instead of a blank chart when the filters leave nothing to draw."""
    figure = go.Figure()
    figure.update_xaxes(visible=False)
    figure.update_yaxes(visible=False)
    figure.add_annotation(
        text=message,
        showarrow=False,
        xref="paper",
        yref="paper",
        x=0.5,
        y=0.5,
        font=dict(size=14, color=INK_MUTED),
    )
    return figure
