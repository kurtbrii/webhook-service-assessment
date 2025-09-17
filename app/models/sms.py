"""SMS webhook data models."""

import re
from pydantic import Field, field_validator
from pydantic.config import ConfigDict

from app.models.base import CommunicationWebhookBase


class SMSWebhook(CommunicationWebhookBase):
    """
    SMS webhook model for validating incoming SMS message data.

    This model validates SMS-related webhook events including incoming and outgoing
    messages with proper E.164 phone number format validation.
    """

    from_number: str = Field(
        ..., description="Sender phone number in E.164 format"
    )

    to_number: str = Field(
        ..., description="Recipient phone number in E.164 format"
    )

    message: str = Field(
        ..., description="SMS message content", min_length=1, max_length=1600
    )

    @field_validator("from_number", "to_number")
    @classmethod
    def validate_phone_number(cls, v: str) -> str:
        """
        Validate phone number format using E.164 standard.

        E.164 format: +[country code][subscriber number]
        Examples: +14155552671, +442071838750
        """
        if not isinstance(v, str):
            raise ValueError("Phone number must be a string")

        # Remove any whitespace
        phone = v.strip()

        # E.164 regex pattern
        e164_pattern = r"^\+[1-9]\d{1,14}$"

        if not re.match(e164_pattern, phone):
            raise ValueError(
                f"Phone number '{phone}' must be in E.164 format "
                f"(e.g., +1234567890). Got: {v}"
            )

        return phone

    @field_validator("message")
    @classmethod
    def validate_message(cls, v: str) -> str:
        """Validate message content."""
        if not isinstance(v, str):
            raise ValueError("Message must be a string")

        # Remove leading/trailing whitespace but preserve internal whitespace
        message = v.strip()

        if not message:
            raise ValueError("Message cannot be empty")

        if len(message) > 1600:
            raise ValueError("Message cannot exceed 1600 characters")

        return message

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "from_number": "+14155552671",
                "to_number": "+14155552672",
                "message": "Your payment of $99.99 has been processed successfully.",
                "timestamp": "2025-09-17T10:30:00Z",
            }
        }
    )

    def __str__(self) -> str:
        """String representation of SMSWebhook."""
        return (
            f"SMSWebhook(from='{self.from_number}', to='{self.to_number}', "
            f"message_length={len(self.message)})"
        )

    def __repr__(self) -> str:
        """Detailed string representation of SMSWebhook."""
        return (
            f"SMSWebhook(from_number='{self.from_number}', "
            f"to_number='{self.to_number}', "
            f"message='{self.message[:50]}...' if len(self.message) > 50 "
            f"else f\"message='{self.message}'\", "
            f"timestamp='{self.timestamp.isoformat()}')"
        )

    @property
    def is_international(self) -> bool:
        """Check if this is an international SMS (different country codes)."""
        from_country = self.from_number[1:3]  # Get country code
        to_country = self.to_number[1:3]  # Get country code
        return from_country != to_country
