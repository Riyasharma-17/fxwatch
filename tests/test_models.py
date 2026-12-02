
import pytest
from pydantic import ValidationError

from fxwatch.models import RateResponse


def test_valid_rate_response():
    payload = {
        "date": "2026-11-20",
        "base": "USD",
        "quote": "INR",
        "rate": 88.5,
    }

    result = RateResponse.model_validate(payload)

    assert result.base == "USD"
    assert result.quote == "INR"
    assert result.rate == 88.5


def test_invalid_rate_response():
    payload = {
        "date": "2026-11-20",
        "base": "USD",
        "quote": "INR",
        "rate": -10,
    }

    with pytest.raises(ValidationError):
        RateResponse.model_validate(payload)
