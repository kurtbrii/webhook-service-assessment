# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

### Essential Commands
```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests
python -m pytest tests/ -v

# Run tests with coverage
python -m pytest tests/ --cov=app --cov-report=term-missing

# Run type checking
mypy app/ --ignore-missing-imports

# Format code (when available)
black app/ tests/

# Run specific test file
python -m pytest tests/unit/test_main.py -v

# Run specific test function
python -m pytest tests/unit/test_main.py::test_app_initialization -v

# Start development server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Testing Requirements
- **Minimum Coverage**: 80% (90% for critical paths)
- **Test Organization**: Unit tests in `tests/unit/`, integration tests in `tests/integration/`
- **Test Pattern**: Follow AAA (Arrange, Act, Assert) pattern
- **Async Testing**: Use pytest-asyncio for async function testing

## Architecture Overview

### High-Level Architecture
This is a FastAPI webhook service implementing clean architecture patterns with clear separation of concerns:

1. **API Layer**: FastAPI routes in `app/api/` handling HTTP requests
2. **Validation Layer**: Pydantic models in `app/models/` for request/response validation
3. **Business Logic Layer**: Services in `app/services/` processing webhook data
4. **Infrastructure Layer**: Core utilities for configuration, logging, and error handling

### Core Components

#### Webhook Endpoints
- `POST /api/v1/webhooks/payment` - Payment webhook processing
- `POST /api/v1/webhooks/sms` - SMS webhook processing
- `POST /api/v1/webhooks/email` - Email webhook processing
- `GET /api/v1/webhooks` - List available webhook types
- `GET /api/v1/webhooks/{type}` - Get webhook type information

#### Request Validation
Each webhook type has strict Pydantic model validation:
- **Payment**: `event_type`, `amount`, `currency`, `customer_id`, `timestamp`
- **SMS**: `from_number`, `to_number`, `message`, `timestamp`
- **Email**: `from_email`, `to_email`, `subject`, `timestamp`

#### Service Layer Architecture
Services follow dependency injection pattern and inherit from base service class:
- `PaymentService`: Processes payment webhook events
- `SMSService`: Processes SMS webhook events
- `EmailService`: Processes email webhook events

### Directory Structure
```
app/
├── main.py              # FastAPI app entry point with CORS and logging setup
├── api/
│   ├── routes.py        # Webhook route definitions and validation
│   └── dependencies.py  # Dependency injection (not yet implemented)
├── models/              # Pydantic models for each webhook type (not yet implemented)
├── services/            # Business logic services (not yet implemented)
├── core/
│   ├── config.py        # Application configuration using pydantic-settings
│   ├── logging.py       # Structured logging configuration
│   └── exceptions.py    # Custom exceptions (not yet implemented)
└── utils/               # Utility functions (not yet implemented)
```

## Coding Standards

### Python Requirements
- **Version**: Python 3.8+
- **Type Hints**: Mandatory for all public functions and methods
- **Async/Await**: Use for all I/O operations
- **Naming**: snake_case for functions/variables, PascalCase for classes

### Critical Rules
1. **Validation**: All external inputs must use Pydantic models
2. **Error Handling**: Standardized error responses with proper HTTP status codes
3. **Logging**: All service operations must log appropriate events
4. **Security**: Never log sensitive data or PII
5. **Configuration**: Use pydantic-settings for environment-based configuration

### Pydantic Configuration
Use `ConfigDict` instead of deprecated `class Config`:
```python
from pydantic import ConfigDict

class Settings(BaseSettings):
    model_config = ConfigDict(env_file='.env')
```

## Testing Strategy

### Test Organization
- **Unit Tests**: `tests/unit/` - Test individual components in isolation
- **Integration Tests**: `tests/integration/` - Test API endpoints and service integration
- **Test Fixtures**: `tests/conftest.py` - Shared test configuration and fixtures

### Test Data Management
- Use pytest fixtures for test data setup
- Mock external dependencies in unit tests
- Use TestClient for FastAPI endpoint testing
- Follow factory pattern for complex test data

### Coverage Requirements
- **Overall**: 80% minimum coverage
- **Critical Paths**: 90% coverage required
- **File Coverage**: No single file below 70% coverage

## Quality Assurance

### BMAD Framework Integration
This project uses the BMAD (Build-Measure-Adapt-Develop) framework:
- **Stories**: Located in `docs/stories/` with structured user stories
- **QA Process**: Automated quality gates with risk assessment
- **Architecture**: Comprehensive documentation in `docs/architecture/`

### Quality Gates
- **Gate Files**: Created in `docs/qa/gates/` after each review
- **Decisions**: PASS/CONCERNS/FAIL/WAIVED with detailed rationale
- **Requirements**: Must meet all acceptance criteria and quality standards

## Development Workflow

### Story Development
1. Stories are located in `docs/stories/` directory
2. Each story has acceptance criteria and implementation tasks
3. QA review updates only the "QA Results" section
4. Gate decisions are stored separately in `docs/qa/gates/`

### Configuration Management
- **Environment Variables**: Use `.env` file (template in `.env.example`)
- **Settings**: Centralized in `app/core/config.py`
- **CORS**: Configured for specific origins in settings

### Logging Standards
- **Format**: Structured logging with timestamp, name, level, message
- **Levels**: Configure appropriate levels for different environments
- **Loggers**: Separate loggers for uvicorn, fastapi, and application

## Security Considerations

### CORS Configuration
- **Allowed Origins**: Specific domains configured in settings
- **Methods**: Restricted to necessary HTTP methods
- **Headers**: Proper CORS headers for cross-origin requests

### Data Validation
- **Input Validation**: All webhook data validated against Pydantic schemas
- **Type Safety**: Strict type checking with mypy
- **Error Messages**: Generic error responses to avoid information leakage

### Deployment Notes
- **Standalone**: No external cloud dependencies
- **Portable**: Can run on any server with Python 3.8+
- **Configuration**: Environment-based for different deployment environments