# Next Steps

## Architect Prompt
Create a FastAPI application with three webhook endpoints (/webhook/payment, /webhook/sms, /webhook/email) using Pydantic models for validation. The app should return 400 for invalid data and 200 for valid data. Include a README with curl examples. The payment model validates event_type, amount, currency, customer_id, timestamp. SMS model validates from_number, to_number, message, timestamp. Email model validates from_email, to_email, subject, timestamp.