"""Creates the Dash application."""

from dash import Dash

import dashboard.theme  # noqa: F401  (registers the Plotly template)
from dashboard.callbacks import register_callbacks
from dashboard.layout import build_layout

FONTS = "https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600&family=Barlow+Semi+Condensed:wght@500&display=swap"


def create_app(*, use_web_fonts: bool = True) -> Dash:
    app = Dash(
        __name__,
        title="Monthly Global Electricity",
        update_title=None,
        external_stylesheets=[FONTS] if use_web_fonts else [],
    )
    app.layout = build_layout()
    register_callbacks()
    return app
