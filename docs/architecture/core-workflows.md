# Core Workflows

## Webhook Processing Workflow

```mermaid
sequenceDiagram
    participant External as External Service
    participant API as FastAPI API
    participant Validator as Pydantic Validator
    participant Service as Business Service
    participant Logger as Logging Service
    participant Response as Response Handler

    External->>API: POST /webhook/{type}
    API->>Validator: Validate request body
    alt Validation Success
        Validator->>Service: Process validated data
        Service->>Logger: Log processing event
        Service->>Response: Return success
        Response->>External: HTTP 200 OK
    else Validation Failed
        Validator->>Response: Return validation error
        Response->>External: HTTP 400 Bad Request
    end
```

## Error Handling Workflow

```mermaid
sequenceDiagram
    participant API as FastAPI API
    participant Exception as Exception Handler
    participant Logger as Error Logger
    participant Response as Error Response

    API->>Exception: Exception occurs
    Exception->>Logger: Log error details
    Exception->>Response: Format error response
    Response->>API: Return error to client
    API->>Client: HTTP 400/500 with error details
```
