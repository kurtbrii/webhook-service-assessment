# Data Models

## PaymentWebhook Model

**Purpose**: Validates and structures payment webhook data from external payment gateways.

**Key Attributes:**
- `event_type`: str - Type of payment event (e.g., 'payment.completed', 'payment.failed')
- `amount`: Decimal - Payment amount with currency precision
- `currency`: str - Three-letter currency code (e.g., 'USD', 'EUR')
- `customer_id`: str - Unique identifier for the customer
- `timestamp`: datetime - When the payment event occurred

**Relationships:**
- Processed by PaymentService
- Validates against currency and amount business rules

## SMSWebhook Model

**Purpose**: Validates and structures SMS webhook data from SMS service providers.

**Key Attributes:**
- `from_number`: str - Sender phone number in E.164 format
- `to_number`: str - Recipient phone number in E.164 format
- `message`: str - SMS message content
- `timestamp`: datetime - When the SMS was sent/received

**Relationships:**
- Processed by SMSService
- Validates phone number formats and message length

## EmailWebhook Model

**Purpose**: Validates and structures email webhook data from email service providers.

**Key Attributes:**
- `from_email`: str - Sender email address
- `to_email`: str - Recipient email address
- `subject`: str - Email subject line
- `timestamp`: datetime - When the email was sent/received

**Relationships:**
- Processed by EmailService
- Validates email address formats and subject length
