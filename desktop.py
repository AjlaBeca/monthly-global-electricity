"""Launch the packaged dashboard in the default browser."""

import webbrowser

from werkzeug.serving import make_server

from dashboard.app import create_app


def main() -> None:
    app = create_app(use_web_fonts=False)
    with make_server("127.0.0.1", 0, app.server, threaded=True) as server:
        url = f"http://127.0.0.1:{server.server_port}/"
        print(f"Monthly Global Electricity is running at {url}", flush=True)
        print("Keep this window open. Press Ctrl+C to stop the dashboard.", flush=True)
        webbrowser.open(url)
        server.serve_forever()


if __name__ == "__main__":
    main()
