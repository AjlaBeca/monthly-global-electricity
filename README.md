# Monthly Global Electricity

An interactive dashboard for TU Wien's Visual Data Science course, by Ajla Beca
and Francisco García Barrada. It shows how countries generate electricity and
how their renewable share and emissions intensity compare.

<a href="docs/screenshots/dashboard-overview.png"><img src="docs/screenshots/dashboard-overview.png" width="700" alt="Monthly Global Electricity dashboard with Austria selected"></a>

## What the dashboard shows

- How a country's monthly electricity mix has changed since 2019.
- How countries rank by renewable share or emissions intensity.
- How renewable share and emissions intensity relate across countries.
- How generation from each source varies by month of the year.

You can filter by country, continent, year, and electricity source. Clicking a country
in the ranking or scatter plot updates the country charts.

The dashboard uses [Ember Monthly Electricity Data](https://ember-energy.org/data/monthly-electricity-data/).
Pandas prepares the data, Plotly draws the charts, and Dash connects the filters and views.
The [data notes](docs/data-notes.md) explain the calculations and how we handle incomplete years.

## Run locally

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run this from
the project folder:

~~~powershell
uv run run.py
~~~

Open [localhost:8050](http://127.0.0.1:8050) in your browser.

## Build for Windows

From the same folder on Windows, run:

~~~powershell
uv run --locked --no-dev --with pyinstaller==6.22.3 python build_exe.py
~~~

Double-click the generated executable in the project folder to open the dashboard.
