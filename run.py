"""Start the dashboard, then open http://127.0.0.1:8050

    uv run run.py            for a clean view, as for a demo
    uv run run.py --debug    reloads on code changes and shows Dash's error panel
"""

import argparse

from dashboard.app import create_app

app = create_app()
server = app.server

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--debug", action="store_true")
    parser.add_argument("--port", type=int, default=8050)
    args = parser.parse_args()
    app.run(debug=args.debug, port=args.port)
