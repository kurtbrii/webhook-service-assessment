# Source Tree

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
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── README.md                  # Project documentation
└── pyproject.toml             # Project configuration
```
