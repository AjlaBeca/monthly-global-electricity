"""Plotly styling shared by every chart."""

import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio

from dashboard.config import FONT_FAMILY, HAIRLINE, INK, INK_MUTED, SOURCE_COLORS, SURFACE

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


def add_sorted_source_hover(figure: go.Figure, x, by_source: pd.DataFrame, y) -> None:
    """Unified-hover breakdown by source, largest first, with each source's share of the row.

    Plotly's unified hover lists traces in a fixed order, so the chart's own traces should set
    hoverinfo="skip" and this invisible trace carries the pre-sorted text instead.
    """
    totals = by_source.sum(axis=1)
    text = [_source_lines(row, total) for (_, row), total in zip(by_source.iterrows(), totals)]
    figure.add_scatter(
        x=x,
        y=y,
        mode="lines",
        line=dict(color="rgba(0,0,0,0)", width=0),
        showlegend=False,
        name="",
        text=text,
        hovertemplate="%{text}<extra></extra>",
    )


def _source_lines(row: pd.Series, total: float) -> str:
    lines = []
    for source, twh in row.sort_values(ascending=False).items():
        if not round(twh, 2) > 0:
            continue
        share = twh / total * 100 if total > 0 else 0
        swatch = f"<span style='color:{SOURCE_COLORS[source]}'>■</span>"
        lines.append(f"{swatch} {source}: <b>{twh:.2f} TWh</b> ({share:.1f}%)")
    return "<br>".join(lines)
