"""Build the standalone Windows dashboard. See the README for the command."""

from pathlib import Path

import PyInstaller.__main__

from dashboard.data import preprocess


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    preprocess.main()
    PyInstaller.__main__.run(
        [
            str(root / "desktop.py"),
            "--onefile",
            "--name=MonthlyGlobalElectricity",
            "--noconfirm",
            "--noupx",
            f"--specpath={root / 'build'}",
            f"--workpath={root / 'build'}",
            f"--distpath={root}",
            "--collect-data=dash",
            "--collect-data=plotly",
            f"--add-data={root / 'dashboard/assets'}:dashboard/assets",
            f"--add-data={preprocess.ANNUAL_PARQUET}:data/processed",
            f"--add-data={preprocess.MONTHLY_PARQUET}:data/processed",
        ]
    )
