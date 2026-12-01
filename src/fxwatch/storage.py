
import csv
import json
from pathlib import Path
from collections.abc import Iterator

from fxwatch.models import Report


def report_rows(report: Report) -> Iterator[dict]:
    """Yield report rows one at a time."""
    for rate in report.results:
        yield {
            "date": rate.date.isoformat(),
            "base": rate.base,
            "quote": rate.quote,
            "rate": rate.rate,
        }


def save_json(report: Report, output_path: Path) -> None:
    """Save the complete report as JSON."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    output_path.write_text(
        report.model_dump_json(indent=2),
        encoding="utf-8",
    )


def save_csv(report: Report, output_path: Path) -> None:
    """Save rate records as CSV."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = ["date", "base", "quote", "rate"]

    with output_path.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(report_rows(report))
