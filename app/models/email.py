"""Email webhook data models."""

from pydantic import Field, field_validator, EmailStr
from pydantic.config import ConfigDict

from app.models.base import CommunicationWebhookBase


class EmailWebhook(CommunicationWebhookBase):
    """
    Email webhook model for validating incoming email message data.

    This model validates email-related webhook events including incoming and outgoing
    emails with proper email format validation and subject length restrictions.
    """

    from_email: EmailStr = Field(
        ..., description="Sender email address"
    )

    to_email: EmailStr = Field(
        ..., description="Recipient email address"
    )

    subject: str = Field(
        ..., description="Email subject line", min_length=1, max_length=998
    )

    @field_validator("subject")
    @classmethod
    def validate_subject(cls, v: str) -> str:
        """Validate subject line."""
        if not isinstance(v, str):
            raise ValueError("Subject must be a string")

        # Remove leading/trailing whitespace
        subject = v.strip()

        if not subject:
            raise ValueError("Subject cannot be empty")

        if len(subject) > 998:
            raise ValueError("Subject cannot exceed 998 characters (RFC 5322 limit)")

        # Check for potential header injection
        if "\n" in subject or "\r" in subject:
            raise ValueError("Subject cannot contain newline characters")

        return subject

    @field_validator("from_email", "to_email")
    @classmethod
    def validate_email_length(cls, v: str) -> str:
        """Validate email address length."""
        if len(v) > 254:
            raise ValueError("Email address cannot exceed 254 characters")

        return v

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "from_email": "noreply@example.com",
                "to_email": "customer@example.com",
                "subject": "Your payment has been processed",
                "timestamp": "2025-09-17T10:30:00Z",
            }
        }
    )

    def __str__(self) -> str:
        """String representation of EmailWebhook."""
        return (
            f"EmailWebhook(from='{self.from_email}', to='{self.to_email}', "
            f"subject='{self.subject}')"
        )

    def __repr__(self) -> str:
        """Detailed string representation of EmailWebhook."""
        return (
            f"EmailWebhook(from_email='{self.from_email}', "
            f"to_email='{self.to_email}', "
            f"subject='{self.subject}', "
            f"timestamp='{self.timestamp.isoformat()}')"
        )

    @property
    def is_transactional(self) -> bool:
        """Check if this appears to be a transactional email based on subject."""
        transactional_keywords = [
            "payment",
            "invoice",
            "receipt",
            "order",
            "shipping",
            "account",
            "verification",
            "password",
            "security",
            "confirmation",
            "notification",
            "alert",
        ]
        subject_lower = self.subject.lower()
        return any(keyword in subject_lower for keyword in transactional_keywords)

    @property
    def is_same_domain(self) -> bool:
        """Check if sender and recipient are on the same domain."""
        from_domain = self.from_email.split("@")[1].lower()
        to_domain = self.to_email.split("@")[1].lower()
        return from_domain == to_domain
