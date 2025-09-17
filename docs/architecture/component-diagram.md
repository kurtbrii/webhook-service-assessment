# Component Diagram

```mermaid
graph LR
    subgraph "API Layer"
        A[FastAPI Router] --> B[Payment Handler]
        A --> C[SMS Handler]
        A --> D[Email Handler]
    end

    subgraph "Validation Layer"
        B --> E[PaymentWebhook Model]
        C --> F[SMSWebhook Model]
        D --> G[EmailWebhook Model]
    end

    subgraph "Service Layer"
        E --> H[PaymentService]
        F --> I[SMSService]
        G --> J[EmailService]
    end

    subgraph "Infrastructure Layer"
        H --> K[Logging Service]
        I --> K
        J --> K
        K --> L[Error Handler]
        L --> M[Response Formatter]
    end

    M --> N[HTTP Response]
```
