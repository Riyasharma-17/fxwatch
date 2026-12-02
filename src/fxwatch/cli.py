
import argparse
import asyncio
from pathlib import Path

from fxwatch.service import FxService
from fxwatch.storage import save_json, save_csv


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Fetch currency exchange rates concurrently."
    )

    parser.add_argument(
        "--bases",
        nargs="+",
        required=True,
        help="Base currencies, e.g. USD EUR GBP",
    )

    parser.add_argument(
        "--targets",
        nargs="+",
        required=True,
        help="Target currencies, e.g. INR JPY AUD",
    )

    parser.add_argument(
        "--out",
        required=True,
        help="Output file, e.g. report.json or report.csv",
    )

    return parser.parse_args()


def print_summary(report) -> None:
    print("\nEXCHANGE RATE SUMMARY")
    print("-" * 45)
    print(f"{'BASE':<10}{'TARGET':<10}{'RATE':<15}")
    print("-" * 45)

    for rate in report.results:
        print(f"{rate.base:<10}{rate.quote:<10}{rate.rate:<15.4f}")

    print("-" * 45)
    print(f"Successful rates: {len(report.results)}")
    print(f"Errors: {len(report.errors)}")

    for error in report.errors:
        print(f"ERROR: {error}")


async def run() -> None:
    args = parse_args()

    service = FxService()

    report = await service.fetch_report(
        args.bases,
        args.targets,
    )

    output_path = Path(args.out)

    if output_path.suffix.lower() == ".json":
        save_json(report, output_path)

    elif output_path.suffix.lower() == ".csv":
        save_csv(report, output_path)

    else:
        raise ValueError("Output file must end in .json or .csv")

    print_summary(report)
    print(f"\nReport saved to: {output_path}")


def main() -> None:
    asyncio.run(run())


if __name__ == "__main__":
    main()
