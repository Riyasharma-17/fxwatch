# who contacts the outside world and brings information back - is responsible for communicating with the Frankfurter API
import types

import httpx

from fxwatch.errors import FxApiError, InvalidCurrencyError
from fxwatch.models import RateResponse


class FxClient:
    def __init__(self) -> None:
        self._client = httpx.AsyncClient(  # object - jo internet se data laa sakta hai.
            base_url="https://api.frankfurter.dev/v2",
            timeout=httpx.Timeout(10.0),
        )

    async def __aenter__(self) -> "FxClient":
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: types.TracebackType | None,
    ) -> None:
        await self._client.aclose()

    async def fetch_rates(
        self,
        base: str,
        targets: list[str],
    ) -> list[RateResponse]:
        params = {
            "base": base,
            "quotes": ",".join(targets),
        }

        try:
            response = await self._client.get("/rates", params=params)
            response.raise_for_status()

            data = response.json()

            return [
                RateResponse.model_validate(item)
                for item in data
            ]

        except httpx.HTTPStatusError as exc:
            if exc.response.status_code in (404, 422):
                raise InvalidCurrencyError(
                    f"Invalid currency: {base} or one of {targets}"
                ) from exc

            raise FxApiError(
                f"API request failed: HTTP {exc.response.status_code}"
            ) from exc

        except httpx.TimeoutException as exc:
            raise FxApiError("Request timed out") from exc

        except httpx.RequestError as exc:
            raise FxApiError(f"Network error: {exc}") from exc