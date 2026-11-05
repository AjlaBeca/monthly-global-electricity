"""Registry of visualizations. The layout and callbacks are built from this list.

To add a chart: copy _example_view.py, then import it and add it to VIEWS.
"""

from dashboard.views import mix_over_time, ranking, renewables_vs_intensity, seasonality

VIEWS = [
    ranking.VIEW,
    mix_over_time.VIEW,
    renewables_vs_intensity.VIEW,
    seasonality.VIEW,
]
