| Block | Topics |
| --- | --- |
| **01** | **Clean, idiomatic Python**<br>

<br>Write clean, idiomatic Python using functions, classes, modules, comprehensions, exceptions, and common standard-library utilities.

 |
| **02** | **Core data structures**<br>

<br>Reason confidently about core data structures: lists, tuples, sets, dictionaries, iterators, generators, and when to use each.

 |
| **03** | **Type hints & typed models**<br>

<br>Use type hints, dataclass/Pydantic-style models, and static analysis to make interfaces explicit and catch mistakes earlier.

 |
| **04** | **Mutability, scope & failure modes**<br>

<br>Understand mutability, references, scope, exceptions, context managers, and common Python failure modes.

 |
| **05** | **Files, paths, env vars & serialization**<br>

<br>Work with files, paths, environment variables, JSON, CSV, and basic serialization.

 |
| **06** | **Sync vs async execution**<br>

<br>Understand synchronous vs asynchronous execution; use async / await to perform concurrent network/API calls without blocking.

 |
| **07** | **Environments & dependencies with uv**<br>

<br>Manage virtual environments and dependencies with uv; understand pyproject.toml, dependency locking, and reproducible environments.

 |
| **08** | **Modules & packages**<br>

<br>Structure larger programs into modules and packages instead of writing everything in one script.

 |
| **09** | **Unit tests and debugging**<br>

<br>Write basic unit tests with pytest and learn to debug using stack traces, logs, and breakpoints.

 |
| **10** | **Outcome**<br>

<br>Build a small multi-file Python application that is typed, tested, dependency-managed, and capable of making concurrent external API calls.

## fxwatch — Our engineering mission
Project objective
Hands-on build

### FXWatch
A concurrent currency-rate CLI that fetches exchange rates, handles partial failures, and produces JSON or CSV reports.

Python engineering
Modules, models, types, exceptions, tests

Async programming
HTTPX, gather, semaphores, retries

Data engineering
Validation, JSON, CSV, serialization

Developer workflow
uv, pytest, Ruff, mypy, Git

### what we're building
Suppose you run:
uv run fxwatch --bases USD EUR GBP --targets INR JPY AUD --out report.json

Your application should:
1. Read the base currencies: USD, EUR, GBP.
2. Read the target currencies: INR, JPY, AUD.
3. Send three API requests—one per base currency.
4. Run those requests concurrently, with a maximum of five at once.
5. Validate the API responses.
6. Record failures without losing successful results.
7. Save the report as JSON or CSV.
8. Print a readable summary.

### client.py 
is responsible for communicating with the Frankfurter API.

Its job is to:
1. Construct an HTTP request.
2. Send that request to Frankfurter.
3. Wait for the server's response.
4. Check whether the request succeeded.
5. Convert the response JSON into validated Python models.
6. Handle network errors, timeouts and invalid responses.
7. Return clean data to the rest of our application.
The client should not decide how the whole report is generated or saved. That's another module's responsibility.

 -- HTTP is a communication protocol used by applications to exchange information over the web.

Your Python program acts as the client. Frankfurter's server receives the request and sends a response.

-- HTTPX is a Python library - allows our code to communicate with HTTP servers.