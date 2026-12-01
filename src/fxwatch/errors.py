
class FxApiError(Exception):
    """Raised when an FX API request fails."""


class InvalidCurrencyError(FxApiError):
    """Raised when the API rejects a currency code."""
