# REST API Specification

```yaml
openapi: 3.0.0
info:
  title: FastAPI Webhook Service
  version: 1.0.0
  description: A webhook service for processing payment, SMS, and email events
servers:
  - url: http://localhost:8000
    description: Local development server

paths:
  /webhook/payment:
    post:
      summary: Process payment webhook
      description: Validates and processes payment webhook data
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/PaymentWebhook'
      responses:
        '200':
          description: Payment webhook processed successfully
          content:
            application/json:
              schema:
                type: object
                properties:
                  status:
                    type: string
                    example: success
                  message:
                    type: string
                    example: Payment webhook processed
                  timestamp:
                    type: string
                    format: date-time
        '400':
          description: Invalid payment webhook data
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'

  /webhook/sms:
    post:
      summary: Process SMS webhook
      description: Validates and processes SMS webhook data
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/SMSWebhook'
      responses:
        '200':
          description: SMS webhook processed successfully
          content:
            application/json:
              schema:
                type: object
                properties:
                  status:
                    type: string
                    example: success
                  message:
                    type: string
                    example: SMS webhook processed
                  timestamp:
                    type: string
                    format: date-time
        '400':
          description: Invalid SMS webhook data
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'

  /webhook/email:
    post:
      summary: Process email webhook
      description: Validates and processes email webhook data
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/EmailWebhook'
      responses:
        '200':
          description: Email webhook processed successfully
          content:
            application/json:
              schema:
                type: object
                properties:
                  status:
                    type: string
                    example: success
                  message:
                    type: string
                    example: Email webhook processed
                  timestamp:
                    type: string
                    format: date-time
        '400':
          description: Invalid email webhook data
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ErrorResponse'

components:
  schemas:
    PaymentWebhook:
      type: object
      required:
        - event_type
        - amount
        - currency
        - customer_id
        - timestamp
      properties:
        event_type:
          type: string
          description: Type of payment event
          example: payment.completed
        amount:
          type: number
          format: decimal
          description: Payment amount
          example: 99.99
        currency:
          type: string
          description: Three-letter currency code
          example: USD
        customer_id:
          type: string
          description: Customer identifier
          example: cust_123456789
        timestamp:
          type: string
          format: date-time
          description: Event timestamp
          example: 2024-09-17T12:00:00Z

    SMSWebhook:
      type: object
      required:
        - from_number
        - to_number
        - message
        - timestamp
      properties:
        from_number:
          type: string
          description: Sender phone number in E.164 format
          example: +1234567890
        to_number:
          type: string
          description: Recipient phone number in E.164 format
          example: +0987654321
        message:
          type: string
          description: SMS message content
          example: Hello from webhook service
        timestamp:
          type: string
          format: date-time
          description: Event timestamp
          example: 2024-09-17T12:00:00Z

    EmailWebhook:
      type: object
      required:
        - from_email
        - to_email
        - subject
        - timestamp
      properties:
        from_email:
          type: string
          format: email
          description: Sender email address
          example: sender@example.com
        to_email:
          type: string
          format: email
          description: Recipient email address
          example: recipient@example.com
        subject:
          type: string
          description: Email subject line
          example: Webhook Notification
        timestamp:
          type: string
          format: date-time
          description: Event timestamp
          example: 2024-09-17T12:00:00Z

    ErrorResponse:
      type: object
      properties:
        error:
          type: object
          properties:
            code:
              type: string
              example: VALIDATION_ERROR
            message:
              type: string
              example: Invalid request data
            details:
              type: object
              description: Detailed error information
            timestamp:
              type: string
              format: date-time
            request_id:
              type: string
              description: Unique request identifier
```
