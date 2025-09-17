"""Base model classes for webhook data validation."""

from datetime import datetime
from typing import Any
from pydantic import BaseModel, Field, field_validator
from pydantic.types import Decimal
from pydantic.config import ConfigDict


class WebhookBase(BaseModel):
    """Base class for all webhook models with common functionality."""

    timestamp: datetime = Field(
        ..., description="Timestamp when the webhook event occurred"
    )

    model_config = ConfigDict(
        json_encoders={datetime: lambda v: v.isoformat()},
        json_schema_extra={"example": {"timestamp": "2025-09-17T10:30:00Z"}},
    )

    @field_validator("timestamp", mode="before")
    @classmethod
    def validate_timestamp(cls, v: Any) -> datetime:
        """Validate and parse timestamp field."""
        if isinstance(v, str):
            try:
                # Try ISO format first
                return datetime.fromisoformat(v.replace("Z", "+00:00"))
            except ValueError:
                try:
                    # Try common formats
                    return datetime.strptime(v, "%Y-%m-%d %H:%M:%S")
                except ValueError:
                    raise ValueError(f"Invalid timestamp format: {v}")
        elif isinstance(v, datetime):
            return v
        else:
            raise ValueError(f"Timestamp must be string or datetime, got {type(v)}")


class FinancialWebhookBase(WebhookBase):
    """Base class for financial webhook models with amount validation."""

    model_config = ConfigDict(
        json_encoders={datetime: lambda v: v.isoformat(), Decimal: lambda v: str(v)}
    )


class CommunicationWebhookBase(WebhookBase):
    """Base class for communication webhook models."""
