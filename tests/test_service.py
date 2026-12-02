
import asyncio

import httpx
import pytest
import respx

from fxwatch.service import FxService


BASE_URL = "https://api.frankfurter.dev/v2"


def make_rate(base: str) -> list[dict]:
    return [
        {
            "date": "2026-11-30",
            "base": base,
            "quote": "INR",
            "rate": 92.73,
        }
    ]


@pytest.mark.asyncio
async def test_service_preserves_base_order():
    async with respx.mock(base_url=BASE_URL) as router:

        async def handler(request: httpx.Request):
            base = request.url.params["base"]

            # Deliberately finish in a different order
            delays = {"USD": 0.03, "EUR": 0.02, "GBP": 0.01}
            await asyncio.sleep(delays[base])

            return httpx.Response(200, json=make_rate(base))

        router.get("/rates").mock(side_effect=handler)

        service = FxService()
        report = await service.fetch_report(
            ["USD", "EUR", "GBP"],
            ["INR"],
        )

        returned_bases = [rate.base for rate in report.results]

        assert returned_bases == ["USD", "EUR", "GBP"]
        assert report.errors == []


@pytest.mark.asyncio
async def test_service_handles_partial_failure():
    async with respx.mock(base_url=BASE_URL) as router:

        async def handler(request: httpx.Request):
            base = request.url.params["base"]

            if base == "EUR":
                return httpx.Response(404)

            return httpx.Response(200, json=make_rate(base))

        router.get("/rates").mock(side_effect=handler)

        service = FxService()
        report = await service.fetch_report(
            ["USD", "EUR", "GBP"],
            ["INR"],
        )

        returned_bases = [rate.base for rate in report.results]

        assert returned_bases == ["USD", "GBP"]
        assert len(report.errors) == 1
        assert "EUR" in report.errors[0]


@pytest.mark.asyncio
async def test_service_limits_concurrency():
    active_requests = 0
    max_active_requests = 0

    async with respx.mock(base_url=BASE_URL) as router:

        async def handler(request: httpx.Request):
            nonlocal active_requests, max_active_requests

            active_requests += 1
            max_active_requests = max(
                max_active_requests,
                active_requests,
            )

            await asyncio.sleep(0.05)

            active_requests -= 1

            base = request.url.params["base"]
            return httpx.Response(200, json=make_rate(base))

        router.get("/rates").mock(side_effect=handler)

        service = FxService()

        await service.fetch_report(
            ["USD", "EUR", "GBP", "JPY", "CAD", "AUD", "CHF"],
            ["INR"],
        )

        assert max_active_requests <= 5
        assert max_active_requests > 1
