# Coding Standards

## Core Standards
- **Languages & Runtimes**: Python 3.8+ with type hints
- **Style & Linting**: Black for formatting, Flake8 for linting
- **Test Organization**: pytest with test discovery

## Naming Conventions

| Element | Convention | Example |
|---------|------------|---------|
| Classes | PascalCase | `PaymentWebhook` |
| Functions | snake_case | `process_payment()` |
| Variables | snake_case | `customer_id` |
| Constants | UPPER_SNAKE_CASE | `MAX_MESSAGE_LENGTH` |
| Files | snake_case | `payment_service.py` |

## Critical Rules
- **Type Hints**: All public functions and methods must have type hints
- **Validation**: All external inputs must be validated using Pydantic models
- **Error Handling**: All routes must use standardized error response format
- **Logging**: All service operations must log appropriate events
- **Security**: Never log sensitive data or PII

## Language-Specific Guidelines

### Python Specifics
- **Async/Await**: Use async/await for I/O operations
- **Dependency Injection**: Use FastAPI dependency injection system
- **Configuration**: Use pydantic-settings for configuration management
- **Testing**: Use pytest-asyncio for async function testing
