"""Payment webhook data models."""

from typing import Literal
from pydantic import Field, field_validator
from pydantic.types import Decimal
from pydantic.config import ConfigDict

from app.models.base import FinancialWebhookBase


class PaymentWebhook(FinancialWebhookBase):
    """
    Payment webhook model for validating incoming payment event data.

    This model validates payment-related webhook events including payment
    completions, failures, refunds, and other financial transactions.
    """

    event_type: Literal[
        "payment.completed",
        "payment.failed",
        "payment.refunded",
        "payment.partially_refunded",
        "payment.disputed",
        "payment.resolved",
    ] = Field(..., description="Type of payment event")

    amount: Decimal = Field(
        ..., description="Payment amount with currency precision", gt=0
    )

    currency: str = Field(
        ...,
        description="Three-letter currency code (e.g., USD, EUR)",
        min_length=3,
        max_length=3,
    )

    customer_id: str = Field(
        ..., description="Unique identifier for the customer", min_length=1
    )

    @field_validator("customer_id")
    @classmethod
    def validate_customer_id(cls, v: str) -> str:
        """Validate customer_id format."""
        if not isinstance(v, str):
            raise ValueError("Customer ID must be a string")

        if not v.strip():
            raise ValueError("Customer ID cannot be empty")

        # Remove leading/trailing whitespace
        return v.strip()

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "event_type": "payment.completed",
                "amount": "99.99",
                "currency": "USD",
                "customer_id": "cust_123456789",
                "timestamp": "2025-09-17T10:30:00Z",
            }
        },
        json_encoders={Decimal: lambda v: str(v)},
    )

    def __str__(self) -> str:
        """String representation of PaymentWebhook."""
        return (
            f"PaymentWebhook(event_type='{self.event_type}', "
            f"amount={self.amount} {self.currency}, customer_id='{self.customer_id}')"
        )

    def __repr__(self) -> str:
        """Detailed string representation of PaymentWebhook."""
        return (
            f"PaymentWebhook(event_type='{self.event_type}', "
            f"amount={self.amount}, currency='{self.currency}', "
            f"customer_id='{self.customer_id}', "
            f"timestamp='{self.timestamp.isoformat()}')"
        )
