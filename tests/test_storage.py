
import csv
import json

from fxwatch.models import RateResponse, Report
from fxwatch.storage import save_json, save_csv, report_rows


def make_report() -> Report:
    return Report(
        requested_bases=["USD"],
        requested_targets=["INR", "JPY"],
        results=[
            RateResponse(
                date="2026-11-30",
                base="USD",
                quote="INR",
                rate=92.73,
            ),
            RateResponse(
                date="2026-11-30",
                base="USD",
                quote="JPY",
                rate=159.53,
            ),
        ],
    )


def test_save_json(tmp_path):
    report = make_report()
    output = tmp_path / "reports" / "report.json"

    save_json(report, output)

    saved_data = json.loads(output.read_text(encoding="utf-8"))

    assert saved_data["requested_bases"] == ["USD"]
    assert len(saved_data["results"]) == 2
    assert saved_data["results"][0]["quote"] == "INR"


def test_save_csv(tmp_path):
    report = make_report()
    output = tmp_path / "reports" / "report.csv"

    save_csv(report, output)

    with output.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 2
    assert rows[0]["base"] == "USD"
    assert rows[0]["quote"] == "INR"
    assert float(rows[0]["rate"]) == 92.73


def test_report_rows_is_generator():
    report = make_report()

    rows = report_rows(report)

    assert iter(rows) is rows
    assert next(rows)["quote"] == "INR"
    assert next(rows)["quote"] == "JPY"
