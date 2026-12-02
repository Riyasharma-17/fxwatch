
import httpx
import pytest
import respx

from fxwatch.client import FxClient
from fxwatch.errors import FxApiError, InvalidCurrencyError


BASE_URL = "https://api.frankfurter.dev/v2"


@pytest.mark.asyncio
async def test_fetch_rates_success():
    with respx.mock(base_url=BASE_URL) as router:
        route = router.get("/rates").mock(
            return_value=httpx.Response(
                200,
                json=[
                    {
                        "date": "2026-11-30",
                        "base": "USD",
                        "quote": "INR",
                        "rate": 92.73,
                    },
                    {
                        "date": "2026-11-30",
                        "base": "USD",
                        "quote": "JPY",
                        "rate": 159.53,
                    },
                ],
            )
        )

        async with FxClient() as client:
            rates = await client.fetch_rates("USD", ["INR", "JPY"])

        assert route.called
        assert len(rates) == 2
        assert rates[0].base == "USD"
        assert rates[0].quote == "INR"
        assert rates[0].rate == 92.73


@pytest.mark.asyncio
async def test_fetch_rates_404():
    with respx.mock(base_url=BASE_URL) as router:
        router.get("/rates").mock(
            return_value=httpx.Response(404)
        )

        async with FxClient() as client:
            with pytest.raises(InvalidCurrencyError):
                await client.fetch_rates("XYZ", ["INR"])


@pytest.mark.asyncio
async def test_fetch_rates_422():
    with respx.mock(base_url=BASE_URL) as router:
        router.get("/rates").mock(
            return_value=httpx.Response(422)
        )

        async with FxClient() as client:
            with pytest.raises(InvalidCurrencyError):
                await client.fetch_rates("USD", ["XYZ"])


@pytest.mark.asyncio
async def test_fetch_rates_timeout():
    with respx.mock(base_url=BASE_URL) as router:
        router.get("/rates").mock(
            side_effect=httpx.ReadTimeout("Request timed out")
        )

        async with FxClient() as client:
            with pytest.raises(FxApiError, match="timed out"):
                await client.fetch_rates("USD", ["INR"])
