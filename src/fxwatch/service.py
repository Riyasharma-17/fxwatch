import asyncio

from fxwatch.client import FxClient
from fxwatch.config import settings
from fxwatch.models import Report, RateResponse

class FxService: #service coordinator
    def __init__(self) -> None:
        self._semaphore = asyncio.Semaphore(
            settings.max_concurrency
        )

    async def _fetch_one(
        self,
        client: FxClient,
        base: str,
        targets: list[str],
    ) -> list[RateResponse]:

        async with self._semaphore:
            return await client.fetch_rates(base, targets)

    
    async def fetch_report(
        self,
        bases: list[str],
        targets: list[str],
    ) -> Report:

        # Remove duplicates while preserving order
        bases = list(dict.fromkeys(base.upper() for base in bases))
        targets = list(dict.fromkeys(target.upper() for target in targets))

        results: list[RateResponse] = []
        errors: list[str] = []

        async with FxClient() as client:

            tasks = [
                self._fetch_one(client, base, targets)
                for base in bases
            ]

            responses = await asyncio.gather(
                *tasks,
                return_exceptions=True,
            )

        for base, response in zip(bases, responses):

            if isinstance(response, Exception):
                errors.append(f"{base}: {response}")
            else:
                results.extend(response)

        return Report(
            requested_bases=bases,
            requested_targets=targets,
            results=results,
            errors=errors,
        )
