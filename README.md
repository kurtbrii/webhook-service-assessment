# Webhook Service

A robust FastAPI-based webhook service designed to handle payment, SMS, and email webhooks with comprehensive validation, structured logging, and clean architecture patterns.

## Table of Contents

- [Overview](#overview)
- [Technology Stack](#technology-stack)
- [System Requirements](#system-requirements)
- [Installation & Setup](#installation--setup)
- [API Endpoints](#api-endpoints)
- [Usage Examples](#usage-examples)
- [Response Formats](#response-formats)
- [Error Handling](#error-handling)
- [Running the Application](#running-the-application)
- [Testing](#testing)
- [Project Structure](#project-structure)

## Overview

This webhook service provides a secure and reliable way to process three types of webhooks:

- **Payment Webhooks**: Handle payment events with financial validation
- **SMS Webhooks**: Process SMS messages with E.164 phone number validation
- **Email Webhooks**: Manage email events with email format validation

The service implements clean architecture patterns with comprehensive input validation, structured logging, and standardized error responses.

## Technology Stack

| Component | Technology | Version | Purpose |
|-----------|------------|---------|---------|
| **Runtime** | Python | 3.8+ | Primary development language |
| **Framework** | FastAPI | 0.104.1 | Web framework with automatic OpenAPI docs |
| **Validation** | Pydantic | 2.5.0 | Data validation and serialization |
| **Server** | Uvicorn | 0.24.0 | ASGI server |
| **Testing** | pytest | 7.4.3 | Unit and integration testing |
| **Type Checking** | mypy | 1.7.1 | Static type checking |

## System Requirements

- **Python**: 3.8 or higher
- **Memory**: Minimum 128MB RAM
- **Storage**: 50MB disk space
- **Network**: Port 8000 (configurable)

## Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd webhook
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file based on the template:

```bash
cp .env.example .env
```

Configure your environment variables:

```env
# Application Settings
APP_NAME=WebhookService
DEBUG=true
ENVIRONMENT=development

# Server Configuration
HOST=0.0.0.0
PORT=8000

# CORS Settings (comma-separated origins)
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8080

# Logging
LOG_LEVEL=INFO
```

### 5. Verify Installation

```bash
python -m pytest tests/ -v
```

## API Endpoints

### Base URL
```
http://localhost:8000/api/v1
```

### Available Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/webhooks/payment` | Process payment webhook events |
| `POST` | `/webhooks/sms` | Process SMS webhook events |
| `POST` | `/webhooks/email` | Process email webhook events |
| `GET` | `/webhooks` | List available webhook types |
| `GET` | `/webhooks/{type}` | Get webhook type information |

## Usage Examples

### Payment Webhook

**Request:**
```bash
curl -X POST "http://localhost:8000/api/v1/webhooks/payment" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-token" \
  -d '{
    "event_type": "payment.completed",
    "amount": 99.99,
    "currency": "USD",
    "customer_id": "cust_123456",
    "timestamp": "2024-09-17T12:00:00Z"
  }'
```

**Valid Request Example:**
```json
{
  "event_type": "payment.completed",
  "amount": 99.99,
  "currency": "USD",
  "customer_id": "cust_123456",
  "timestamp": "2024-09-17T12:00:00Z"
}
```

**Invalid Request Example (Negative Amount):**
```json
{
  "event_type": "payment.completed",
  "amount": -10.00,
  "currency": "USD",
  "customer_id": "cust_123456",
  "timestamp": "2024-09-17T12:00:00Z"
}
```

### SMS Webhook

**Request:**
```bash
curl -X POST "http://localhost:8000/api/v1/webhooks/sms" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-token" \
  -d '{
    "from_number": "+1234567890",
    "to_number": "+0987654321",
    "message": "Hello, this is a test message",
    "timestamp": "2024-09-17T12:00:00Z"
  }'
```

**Valid Request Example:**
```json
{
  "from_number": "+1234567890",
  "to_number": "+0987654321",
  "message": "Hello, this is a test message",
  "timestamp": "2024-09-17T12:00:00Z"
}
```

**Invalid Request Example (Invalid Phone Number):**
```json
{
  "from_number": "1234567890",
  "to_number": "0987654321",
  "message": "Hello, this is a test message",
  "timestamp": "2024-09-17T12:00:00Z"
}
```

### Email Webhook

**Request:**
```bash
curl -X POST "http://localhost:8000/api/v1/webhooks/email" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-token" \
  -d '{
    "from_email": "sender@example.com",
    "to_email": "recipient@example.com",
    "subject": "Test Email Subject",
    "timestamp": "2024-09-17T12:00:00Z"
  }'
```

**Valid Request Example:**
```json
{
  "from_email": "sender@example.com",
  "to_email": "recipient@example.com",
  "subject": "Test Email Subject",
  "timestamp": "2024-09-17T12:00:00Z"
}
```

**Invalid Request Example (Invalid Email Format):**
```json
{
  "from_email": "invalid-email",
  "to_email": "recipient@example.com",
  "subject": "Test Email Subject",
  "timestamp": "2024-09-17T12:00:00Z"
}
```

## Response Formats

### Success Response (200 OK)

```json
{
  "status": "success",
  "message": "Payment webhook processed",
  "timestamp": "2024-09-17T12:00:00Z",
  "request_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

### Error Response (400 Bad Request)

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid request data",
    "details": {
      "amount": "Amount must be greater than 0"
    },
    "timestamp": "2024-09-17T12:00:00Z",
    "request_id": "550e8400-e29b-41d4-a716-446655440000"
  }
}
```

## Error Handling

### HTTP Status Codes

| Status Code | Description |
|-------------|-------------|
| `200` | Success - Webhook processed successfully |
| `400` | Bad Request - Validation error or invalid input |
| `404` | Not Found - Webhook type not found |
| `422` | Unprocessable Entity - Invalid request format |
| `500` | Internal Server Error - Server-side error |

### Error Codes

| Error Code | Description |
|-------------|-------------|
| `VALIDATION_ERROR` | Input validation failed |
| `INVALID_WEBHOOK_TYPE` | Unsupported webhook type |
| `MISSING_REQUIRED_FIELD` | Required field is missing |
| `INVALID_FORMAT` | Invalid data format |

## Running the Application

### Development Mode

```bash
# Start the development server with auto-reload
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode

```bash
# Start the production server
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Using Different Configuration

```bash
# Use specific environment file
ENV_FILE=.env.production python -m uvicorn app.main:app --reload
```

### Accessing API Documentation

Once the server is running, you can access:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## Testing

### Running All Tests

```bash
# Run all tests with coverage
python -m pytest tests/ --cov=app --cov-report=term-missing
```

### Running Specific Tests

```bash
# Run unit tests only
python -m pytest tests/unit/ -v

# Run integration tests only
python -m pytest tests/integration/ -v

# Run specific test file
python -m pytest tests/unit/test_models.py -v

# Run specific test function
python -m pytest tests/unit/test_models.py::test_payment_webhook_validation -v
```

### Type Checking

```bash
# Run type checking
mypy app/ --ignore-missing-imports
```

### Code Formatting

```bash
# Format code (if black is available)
black app/ tests/
```

## Project Structure

```
webhook-service/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes.py           # Webhook route definitions
│   │   └── dependencies.py     # Dependency injection
│   ├── models/
│   │   ├── __init__.py
│   │   ├── payment.py          # Payment webhook model
│   │   ├── sms.py              # SMS webhook model
│   │   ├── email.py            # Email webhook model
│   │   └── base.py             # Base model classes
│   ├── services/
│   │   ├── __init__.py
│   │   ├── payment_service.py  # Payment processing logic
│   │   ├── sms_service.py      # SMS processing logic
│   │   ├── email_service.py    # Email processing logic
│   │   └── base.py             # Base service class
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py           # Application configuration
│   │   ├── logging.py          # Logging configuration
│   │   ├── exceptions.py       # Custom exceptions
│   │   └── middleware.py       # Custom middleware
│   └── utils/
│       ├── __init__.py
│       ├── validators.py       # Custom validators
│       └── helpers.py          # Utility functions
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   ├── __init__.py
│   │   ├── test_models.py      # Model validation tests
│   │   ├── test_services.py    # Service logic tests
│   │   └── test_utils.py       # Utility tests
│   ├── integration/
│   │   ├── __init__.py
│   │   ├── test_api.py         # API endpoint tests
│   │   └── test_integration.py # Integration tests
│   └── conftest.py             # Pytest configuration
├── docs/
│   ├── architecture/           # Architecture documentation
│   ├── stories/               # User stories
│   └── qa/                    # Quality assurance documentation
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── README.md                  # Project documentation
└── CLAUDE.md                  # Claude Code instructions
```

## Security Considerations

- **Input Validation**: All external inputs are validated using Pydantic models
- **Data Protection**: No PII data is logged (only domains, lengths, or masked values)
- **CORS**: Configured for secure web access with specific allowed origins
- **Error Messages**: Generic error responses to avoid information leakage
- **Structured Logging**: Comprehensive logging with correlation IDs for troubleshooting

## Deployment

The service is designed to be deployment-ready with:

- **Environment-based configuration** for different deployment stages
- **Container-ready** structure for Docker deployment
- **Standalone operation** with no external cloud dependencies
- **Configurable logging** levels for different environments

## License

This project is licensed under the MIT License.