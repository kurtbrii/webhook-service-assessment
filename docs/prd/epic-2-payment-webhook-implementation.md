# Epic 2: Payment Webhook Implementation

## Goal
Implement the `/webhook/payment` endpoint with complete validation, error handling, and proper response formatting.

### Story 2.1: Payment Endpoint Implementation
As a developer, I want to implement the `/webhook/payment` endpoint, so that payment webhook data can be received and validated.

**Acceptance Criteria:**
1. Create `/webhook/payment` POST endpoint
2. Integrate PaymentWebhook Pydantic model for request validation
3. Return 200 status code for valid payment data
4. Return 400 status code with detailed error message for invalid data
5. Include proper error handling for malformed JSON requests
6. Add logging for received payment events
