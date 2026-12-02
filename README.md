# FXWatch — Async Currency Exchange Rate Monitor

FXWatch is a command-line application built with Python that fetches currency exchange rates concurrently using the [Frankfurter API](https://frankfurter.dev/).

It supports multiple base and target currencies, asynchronous HTTP requests, controlled concurrency, partial failure handling, Pydantic-based response validation, and JSON/CSV report generation.

## Features

- **Asynchronous API requests:** Fetch rates for multiple base currencies concurrently using HTTPX and asyncio.
- **Concurrency control:** Uses `asyncio.Semaphore` to limit simultaneous requests to five.
- **Input deduplication:** Removes duplicate currency codes while preserving their order.
- **Response validation:** Uses Pydantic models to validate API responses.
- **Error handling:** Handles invalid currencies, HTTP errors, timeouts, and network failures.
- **Partial failure support:** Successful requests are retained even when other requests fail.
- **Multiple output formats:** Exports reports as JSON or CSV.
- **Configurable settings:** Supports environment-based configuration for the API URL, timeout, and concurrency limit.
- **Automated testing:** Uses pytest, pytest-asyncio, and respx to test application behaviour without depending on the real API.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Core application |
| HTTPX | Asynchronous HTTP requests |
| asyncio | Concurrent execution |
| Pydantic | Data validation and models |
| Pydantic Settings | Environment-based configuration |
| pytest | Automated testing |
| pytest-asyncio | Asynchronous tests |
| respx | Mocking HTTPX requests |
| uv | Dependency and environment management |

## Installation

### Prerequisites

- Python 3.12 or later
- [uv](https://docs.astral.sh/uv/)

### Clone the repository

```bash
git clone https://github.com/Riyasharma-17/fxwatch.git
cd fxwatch
```

### Install dependencies

```bash
uv sync --all-groups
```

## Usage

Fetch exchange rates for multiple base and target currencies:

```bash
uv run fxwatch --bases USD EUR GBP --targets INR JPY AUD --out report.json
```

Generate a CSV report:

```bash
uv run fxwatch --bases USD EUR GBP --targets INR JPY AUD --out report.csv
```

### CLI Arguments

| Argument | Description | Example |
|---|---|---|
| `--bases` | One or more base currencies | `USD EUR GBP` |
| `--targets` | One or more target currencies | `INR JPY AUD` |
| `--out` | Output report path (`.json` or `.csv`) | `report.json` |

## Configuration

FXWatch supports environment variables with the `FXWATCH_` prefix.

| Environment Variable | Default | Description |
|---|---|---|
| `FXWATCH_BASE_URL` | `https://api.frankfurter.dev/v2` | API base URL |
| `FXWATCH_TIMEOUT` | `10.0` | Request timeout in seconds |
| `FXWATCH_MAX_CONCURRENCY` | `5` | Maximum simultaneous requests |

An optional `.env` file can be used to configure these values.

Example:

```env
FXWATCH_TIMEOUT=15
FXWATCH_MAX_CONCURRENCY=3
```

## Output

### JSON

The JSON report contains:
- Report generation timestamp
- Requested base currencies
- Requested target currencies
- Validated exchange-rate records
- Errors encountered during execution

### CSV

The CSV report contains individual exchange-rate records with the following columns:

```csv
date,base,quote,rate
2026-11-30,USD,INR,92.73
2026-11-30,USD,JPY,159.53
```

*Example values are illustrative.*

## Architecture

```text
fxwatch/
├── src/
│   └── fxwatch/
│       ├── __init__.py
│       ├── config.py       # Application settings
│       ├── models.py       # Pydantic data models
│       ├── errors.py       # Custom exceptions
│       ├── client.py       # Async API client
│       ├── service.py      # Concurrent request orchestration
│       ├── storage.py      # JSON and CSV export
│       └── cli.py          # Command-line interface
│
├── tests/
│   ├── test_models.py
│   ├── test_client.py
│   ├── test_service.py
│   └── test_storage.py
│
├── pyproject.toml
├── uv.lock
├── README.md
└── .gitignore
```

### Request Lifecycle

1. The CLI parses user-provided currencies and output options.
2. The service removes duplicate currency inputs and creates asynchronous fetch tasks.
3. The semaphore controls the maximum number of concurrent requests.
4. The API client sends requests to Frankfurter and validates the returned records.
5. The service collects successful results and records individual failures.
6. The storage module exports the final report in the requested format.

## Testing

Run the complete test suite:

```bash
uv run pytest -v
```

Run individual test modules:

```bash
uv run pytest tests/test_models.py -v
uv run pytest tests/test_client.py -v
uv run pytest tests/test_service.py -v
uv run pytest tests/test_storage.py -v
```

The API tests use mocked HTTP responses, so automated tests do not require live API access.

## API Reference

FXWatch uses the Frankfurter API v2:

- Base URL: `https://api.frankfurter.dev/v2`
- Endpoint: `GET /rates`
- Query parameters: `base` and `quotes`
- Authentication: No API key required

Frankfurter provides reference exchange rates. These should not be treated as guaranteed real-time trading or transaction quotes.

## Engineering Concepts Demonstrated

- Asynchronous programming and concurrency
- HTTP client lifecycle management
- Semaphores and concurrency limits
- Exception handling and partial failure recovery
- Pydantic validation and typed data models
- Environment-based configuration
- Generators and file serialization
- Automated testing with mocked dependencies

---

**FXWatch** — Built to explore reliable asynchronous data fetching, validation, and reporting in Python.
