"""The contract every visualization follows."""

from collections.abc import Callable
from dataclasses import dataclass

import plotly.graph_objects as go


@dataclass(frozen=True)
class Filters:
    """The current state of the dashboard controls, passed to every view."""

    country: str
    year_range: tuple[int, int]
    compare_year: int
    continent: str
    metric: str
    sources: list[str]


@dataclass(frozen=True)
class View:
    """One panel on the board. Add it to VIEWS in views/__init__.py to show it.

    id: unique name, used to build component ids.
    title: receives the current Filters and returns the panel heading.
    render: receives the current Filters and returns the figure.
    slot: where the panel sits. "rail", "wide", "left" and "right" are the first
        screen. "auto" adds a full-width row below it and the page starts to scroll.
    selects_country: clicking a point selects that country in the other views.
        The point's customdata must hold the country name first.
    scrolls: the figure sets its own height and the panel scrolls inside.
    question: research question the view answers (documentation only).
    """

    id: str
    title: Callable[[Filters], str]
    render: Callable[[Filters], go.Figure]
    slot: str = "auto"
    selects_country: bool = False
    scrolls: bool = False
    question: str = ""
