# defines the structure of the information to understand
from datetime import date, datetime, timezone
from pydantic import BaseModel, Field

class RateResponse(BaseModel):
    date: date
    base: str  # Currency we're starting with.
    quote: str # Currency we're converting into.
    rate: float = Field(gt = 0) # greater than zero - An exchange rate should be positive.

class Report(BaseModel):
    generated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    requested_bases: list[str]
    requested_targets: list[str]

    results: list[RateResponse] = Field(default_factory=list)
    errors: list[str] = Field(default_factory=list)