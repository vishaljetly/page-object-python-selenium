"""Thin entrypoint that runs the Playwright/pytest suite with an HTML report.

Equivalent to running pytest directly:
    pytest --html=reports/report.html --self-contained-html
"""

import os
import sys
import datetime as dt

import pytest


def main():
    os.makedirs("reports", exist_ok=True)
    report_name = dt.datetime.utcnow().strftime("report_%Y%m%d_%H%M%S.html")
    report_path = os.path.join("reports", report_name)
    exit_code = pytest.main(
        [
            "tests",
            f"--html={report_path}",
            "--self-contained-html",
        ]
    )
    print(f"HTML report written to: {report_path}")
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
