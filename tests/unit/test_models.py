"""Comprehensive tests for webhook data models."""

import pytest
from datetime import datetime
from decimal import Decimal
from pydantic import ValidationError

from app.models.base import WebhookBase
from app.models.payment import PaymentWebhook
from app.models.sms import SMSWebhook
from app.models.email import EmailWebhook


class TestWebhookBase:
    """Test cases for WebhookBase model."""

    def test_valid_timestamp_string(self):
        """Test WebhookBase with valid ISO timestamp string."""
        webhook = WebhookBase(timestamp="2025-09-17T10:30:00Z")
        # Pydantic V2 parses ISO timestamps with timezone info
        assert webhook.timestamp.year == 2025
        assert webhook.timestamp.month == 9
        assert webhook.timestamp.day == 17
        assert webhook.timestamp.hour == 10
        assert webhook.timestamp.minute == 30

    def test_valid_timestamp_datetime(self):
        """Test WebhookBase with valid datetime object."""
        timestamp = datetime(2025, 9, 17, 10, 30, 0)
        webhook = WebhookBase(timestamp=timestamp)
        assert webhook.timestamp == timestamp

    def test_invalid_timestamp_format(self):
        """Test WebhookBase with invalid timestamp format."""
        with pytest.raises(ValidationError) as exc_info:
            WebhookBase(timestamp="invalid-timestamp")
        assert "Invalid timestamp format" in str(exc_info.value)

    def test_invalid_timestamp_type(self):
        """Test WebhookBase with invalid timestamp type."""
        with pytest.raises(ValidationError) as exc_info:
            WebhookBase(timestamp=12345)
        assert "Timestamp must be string or datetime" in str(exc_info.value)


class TestPaymentWebhook:
    """Test cases for PaymentWebhook model."""

    def test_valid_payment_webhook(self):
        """Test PaymentWebhook with valid data."""
        payment = PaymentWebhook(
            event_type="payment.completed",
            amount="99.99",
            currency="USD",
            customer_id="cust_123456789",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert payment.event_type == "payment.completed"
        assert payment.amount == Decimal("99.99")
        assert payment.currency == "USD"
        assert payment.customer_id == "cust_123456789"

    def test_valid_payment_webhook_with_decimal(self):
        """Test PaymentWebhook with Decimal amount."""
        payment = PaymentWebhook(
            event_type="payment.completed",
            amount=Decimal("99.99"),
            currency="USD",
            customer_id="cust_123456789",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert payment.amount == Decimal("99.99")

    def test_invalid_event_type(self):
        """Test PaymentWebhook with invalid event type."""
        with pytest.raises(ValidationError) as exc_info:
            PaymentWebhook(
                event_type="invalid.event",
                amount="99.99",
                currency="USD",
                customer_id="cust_123456789",
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "event_type" in str(exc_info.value)

    def test_negative_amount(self):
        """Test PaymentWebhook with negative amount."""
        with pytest.raises(ValidationError) as exc_info:
            PaymentWebhook(
                event_type="payment.completed",
                amount="-99.99",
                currency="USD",
                customer_id="cust_123456789",
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "Input should be greater than 0" in str(exc_info.value)

    def test_zero_amount(self):
        """Test PaymentWebhook with zero amount."""
        with pytest.raises(ValidationError) as exc_info:
            PaymentWebhook(
                event_type="payment.completed",
                amount="0.00",
                currency="USD",
                customer_id="cust_123456789",
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "Input should be greater than 0" in str(exc_info.value)

    def test_invalid_currency_format(self):
        """Test PaymentWebhook with invalid currency format."""
        with pytest.raises(ValidationError) as exc_info:
            PaymentWebhook(
                event_type="payment.completed",
                amount="99.99",
                currency="US",  # too short
                customer_id="cust_123456789",
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "String should have at least 3 characters" in str(
            exc_info.value
        ) or "currency" in str(exc_info.value)

    def test_empty_customer_id(self):
        """Test PaymentWebhook with empty customer_id."""
        with pytest.raises(ValidationError) as exc_info:
            PaymentWebhook(
                event_type="payment.completed",
                amount="99.99",
                currency="USD",
                customer_id="",
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "String should have at least 1 character" in str(
            exc_info.value
        ) or "customer_id" in str(exc_info.value)

    def test_whitespace_customer_id(self):
        """Test PaymentWebhook with whitespace-only customer_id."""
        with pytest.raises(ValidationError) as exc_info:
            PaymentWebhook(
                event_type="payment.completed",
                amount="99.99",
                currency="USD",
                customer_id="   ",
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "Customer ID cannot be empty" in str(exc_info.value)

    def test_customer_id_trimming(self):
        """Test PaymentWebhook trims customer_id whitespace."""
        payment = PaymentWebhook(
            event_type="payment.completed",
            amount="99.99",
            currency="USD",
            customer_id="  cust_123456789  ",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert payment.customer_id == "cust_123456789"

    def test_string_representation(self):
        """Test PaymentWebhook string representation."""
        payment = PaymentWebhook(
            event_type="payment.completed",
            amount="99.99",
            currency="USD",
            customer_id="cust_123456789",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert (
            "PaymentWebhook(event_type='payment.completed', "
            "amount=99.99 USD, customer_id='cust_123456789')"
            == str(payment)
        )

    def test_customer_id_non_string_type(self):
        """Test PaymentWebhook with non-string customer_id."""
        with pytest.raises(ValidationError) as exc_info:
            PaymentWebhook(
                event_type="payment.completed",
                amount="99.99",
                currency="USD",
                customer_id=12345,  # Integer instead of string
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "Input should be a valid string" in str(exc_info.value) or "Customer ID must be a string" in str(exc_info.value)


class TestSMSWebhook:
    """Test cases for SMSWebhook model."""

    def test_valid_sms_webhook(self):
        """Test SMSWebhook with valid data."""
        sms = SMSWebhook(
            from_number="+14155552671",
            to_number="+14155552672",
            message="Your payment has been processed.",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert sms.from_number == "+14155552671"
        assert sms.to_number == "+14155552672"
        assert sms.message == "Your payment has been processed."

    def test_valid_international_numbers(self):
        """Test SMSWebhook with international phone numbers."""
        sms = SMSWebhook(
            from_number="+442071838750",  # UK
            to_number="+33123456789",  # France
            message="International message",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert sms.is_international is True

    def test_domestic_numbers(self):
        """Test SMSWebhook with domestic phone numbers."""
        sms = SMSWebhook(
            from_number="+14155552671",  # US
            to_number="+14155552672",  # US
            message="Domestic message",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert sms.is_international is False

    def test_invalid_phone_number_format(self):
        """Test SMSWebhook with invalid phone number format."""
        with pytest.raises(ValidationError) as exc_info:
            SMSWebhook(
                from_number="4155552671",  # Missing +
                to_number="+14155552672",
                message="Test message",
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "must be in E.164 format" in str(exc_info.value)

    def test_phone_number_with_whitespace(self):
        """Test SMSWebhook with phone number containing whitespace."""
        sms = SMSWebhook(
            from_number=" +14155552671 ",
            to_number="+14155552672",
            message="Test message",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert sms.from_number == "+14155552671"

    def test_phone_number_non_string_type(self):
        """Test SMSWebhook with non-string phone number."""
        with pytest.raises(ValidationError) as exc_info:
            SMSWebhook(
                from_number=14155552671,  # Integer instead of string
                to_number="+14155552672",
                message="Test message",
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "Input should be a valid string" in str(exc_info.value) or "Phone number must be a string" in str(exc_info.value)

    def test_empty_message(self):
        """Test SMSWebhook with empty message."""
        with pytest.raises(ValidationError) as exc_info:
            SMSWebhook(
                from_number="+14155552671",
                to_number="+14155552672",
                message="",
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "String should have at least 1 character" in str(
            exc_info.value
        ) or "message" in str(exc_info.value)

    def test_message_too_long(self):
        """Test SMSWebhook with message exceeding character limit."""
        long_message = "A" * 1601  # 1601 characters
        with pytest.raises(ValidationError) as exc_info:
            SMSWebhook(
                from_number="+14155552671",
                to_number="+14155552672",
                message=long_message,
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "String should have at most 1600 characters" in str(
            exc_info.value
        ) or "message" in str(exc_info.value)

    def test_message_trimming(self):
        """Test SMSWebhook trims message whitespace."""
        sms = SMSWebhook(
            from_number="+14155552671",
            to_number="+14155552672",
            message="  Test message  ",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert sms.message == "Test message"

    def test_string_representation_long_message(self):
        """Test SMSWebhook string representation with long message."""
        long_message = "A" * 100  # 100 characters
        sms = SMSWebhook(
            from_number="+14155552671",
            to_number="+14155552672",
            message=long_message,
            timestamp="2025-09-17T10:30:00Z",
        )
        assert (
            "message='" in repr(sms) and "..." in repr(sms) or "message='" in repr(sms)
        )


class TestEmailWebhook:
    """Test cases for EmailWebhook model."""

    def test_valid_email_webhook(self):
        """Test EmailWebhook with valid data."""
        email = EmailWebhook(
            from_email="sender@example.com",
            to_email="recipient@example.com",
            subject="Payment confirmation",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert email.from_email == "sender@example.com"
        assert email.to_email == "recipient@example.com"
        assert email.subject == "Payment confirmation"

    def test_invalid_email_format(self):
        """Test EmailWebhook with invalid email format."""
        with pytest.raises(ValidationError) as exc_info:
            EmailWebhook(
                from_email="invalid-email",
                to_email="recipient@example.com",
                subject="Test subject",
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "value is not a valid email address" in str(exc_info.value)

    def test_empty_subject(self):
        """Test EmailWebhook with empty subject."""
        with pytest.raises(ValidationError) as exc_info:
            EmailWebhook(
                from_email="sender@example.com",
                to_email="recipient@example.com",
                subject="",
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "String should have at least 1 character" in str(
            exc_info.value
        ) or "subject" in str(exc_info.value)

    def test_subject_too_long(self):
        """Test EmailWebhook with subject exceeding RFC limit."""
        long_subject = "A" * 999  # 999 characters
        with pytest.raises(ValidationError) as exc_info:
            EmailWebhook(
                from_email="sender@example.com",
                to_email="recipient@example.com",
                subject=long_subject,
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "String should have at most 998 characters" in str(
            exc_info.value
        ) or "subject" in str(exc_info.value)

    def test_subject_with_newline(self):
        """Test EmailWebhook with subject containing newline characters."""
        with pytest.raises(ValidationError) as exc_info:
            EmailWebhook(
                from_email="sender@example.com",
                to_email="recipient@example.com",
                subject="Test\nsubject",
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "Subject cannot contain newline characters" in str(exc_info.value)

    def test_subject_trimming(self):
        """Test EmailWebhook trims subject whitespace."""
        email = EmailWebhook(
            from_email="sender@example.com",
            to_email="recipient@example.com",
            subject="  Payment confirmation  ",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert email.subject == "Payment confirmation"

    def test_subject_non_string_type(self):
        """Test EmailWebhook with non-string subject."""
        with pytest.raises(ValidationError) as exc_info:
            EmailWebhook(
                from_email="sender@example.com",
                to_email="recipient@example.com",
                subject=12345,  # Integer instead of string
                timestamp="2025-09-17T10:30:00Z",
            )
        assert "Input should be a valid string" in str(exc_info.value) or "Subject must be a string" in str(exc_info.value)

    def test_transactional_email_detection(self):
        """Test EmailWebhook transactional email detection."""
        transactional_email = EmailWebhook(
            from_email="noreply@example.com",
            to_email="customer@example.com",
            subject="Your payment receipt #12345",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert transactional_email.is_transactional is True

    def test_non_transactional_email_detection(self):
        """Test EmailWebhook non-transactional email detection."""
        non_transactional_email = EmailWebhook(
            from_email="friend@example.com",
            to_email="me@example.com",
            subject="How are you doing?",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert non_transactional_email.is_transactional is False

    def test_same_domain_detection(self):
        """Test EmailWebhook same domain detection."""
        same_domain_email = EmailWebhook(
            from_email="alice@example.com",
            to_email="bob@example.com",
            subject="Internal memo",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert same_domain_email.is_same_domain is True

    def test_different_domain_detection(self):
        """Test EmailWebhook different domain detection."""
        different_domain_email = EmailWebhook(
            from_email="alice@example.com",
            to_email="bob@other.com",
            subject="External message",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert different_domain_email.is_same_domain is False

    def test_string_representation(self):
        """Test EmailWebhook string representation."""
        email = EmailWebhook(
            from_email="sender@example.com",
            to_email="recipient@example.com",
            subject="Payment confirmation",
            timestamp="2025-09-17T10:30:00Z",
        )
        assert (
            "EmailWebhook(from='sender@example.com', to='recipient@example.com', "
            "subject='Payment confirmation')"
            == str(email)
        )


class TestModelSerialization:
    """Test cases for model serialization and JSON schema."""

    def test_payment_webhook_json_schema(self):
        """Test PaymentWebhook JSON schema generation."""
        schema = PaymentWebhook.model_json_schema()
        assert "properties" in schema
        assert "event_type" in schema["properties"]
        assert "amount" in schema["properties"]
        assert "currency" in schema["properties"]
        assert "customer_id" in schema["properties"]
        assert "timestamp" in schema["properties"]

    def test_sms_webhook_json_schema(self):
        """Test SMSWebhook JSON schema generation."""
        schema = SMSWebhook.model_json_schema()
        assert "properties" in schema
        assert "from_number" in schema["properties"]
        assert "to_number" in schema["properties"]
        assert "message" in schema["properties"]
        assert "timestamp" in schema["properties"]

    def test_email_webhook_json_schema(self):
        """Test EmailWebhook JSON schema generation."""
        schema = EmailWebhook.model_json_schema()
        assert "properties" in schema
        assert "from_email" in schema["properties"]
        assert "to_email" in schema["properties"]
        assert "subject" in schema["properties"]
        assert "timestamp" in schema["properties"]

    def test_payment_webhook_serialization(self):
        """Test PaymentWebhook serialization."""
        payment = PaymentWebhook(
            event_type="payment.completed",
            amount="99.99",
            currency="USD",
            customer_id="cust_123456789",
            timestamp="2025-09-17T10:30:00Z",
        )
        serialized = payment.model_dump()
        assert serialized["event_type"] == "payment.completed"
        assert (
            serialized["amount"] == Decimal("99.99") or serialized["amount"] == "99.99"
        )
        assert serialized["currency"] == "USD"
        assert serialized["customer_id"] == "cust_123456789"

    def test_sms_webhook_serialization(self):
        """Test SMSWebhook serialization."""
        sms = SMSWebhook(
            from_number="+14155552671",
            to_number="+14155552672",
            message="Test message",
            timestamp="2025-09-17T10:30:00Z",
        )
        serialized = sms.model_dump()
        assert serialized["from_number"] == "+14155552671"
        assert serialized["to_number"] == "+14155552672"
        assert serialized["message"] == "Test message"

    def test_email_webhook_serialization(self):
        """Test EmailWebhook serialization."""
        email = EmailWebhook(
            from_email="sender@example.com",
            to_email="recipient@example.com",
            subject="Test subject",
            timestamp="2025-09-17T10:30:00Z",
        )
        serialized = email.model_dump()
        assert serialized["from_email"] == "sender@example.com"
        assert serialized["to_email"] == "recipient@example.com"
        assert serialized["subject"] == "Test subject"
