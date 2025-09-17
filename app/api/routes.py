from fastapi import APIRouter, HTTPException, Request
from typing import Dict, Any
import uuid
import json
from datetime import datetime

from app.models.payment import PaymentWebhook
from app.models.sms import SMSWebhook
from app.models.email import EmailWebhook
from app.core.logging import get_logger

router = APIRouter()
logger = get_logger(__name__)


@router.get("/webhooks")
async def list_webhooks() -> Dict[str, Any]:
    """List available webhook endpoints"""
    return {
        "webhooks": [
            {"type": "payment", "endpoint": "/api/v1/webhooks/payment"},
            {"type": "sms", "endpoint": "/api/v1/webhooks/sms"},
            {"type": "email", "endpoint": "/api/v1/webhooks/email"},
        ]
    }


@router.get("/webhooks/{webhook_type}")
async def get_webhook_info(webhook_type: str) -> Dict[str, Any]:
    """Get information about a specific webhook type"""
    valid_types = ["payment", "sms", "email"]
    if webhook_type not in valid_types:
        raise HTTPException(
            status_code=404, detail=f"Webhook type '{webhook_type}' not found"
        )

    return {
        "type": webhook_type,
        "endpoint": f"/api/v1/webhooks/{webhook_type}",
        "description": f"Process {webhook_type} webhook events",
    }


@router.post("/webhooks/sms")
async def process_sms_webhook(sms_data: SMSWebhook, request: Request) -> Dict[str, Any]:
    """
    Process SMS webhook events with validation and logging.

    This endpoint validates incoming SMS webhook data using the SMSWebhook model,
    logs the event with correlation ID, and returns appropriate success/error responses.
    """
    correlation_id = str(uuid.uuid4())

    try:
        # Log the received SMS event with correlation ID
        logger.info(
            "SMS webhook received",
            extra={
                "correlation_id": correlation_id,
                "from_number": sms_data.from_number,
                "to_number": sms_data.to_number,
                "message_length": len(sms_data.message),
                "timestamp": sms_data.timestamp.isoformat()
            }
        )

        # Return success response
        return {
            "status": "success",
            "message": "SMS webhook processed",
            "timestamp": datetime.utcnow().isoformat(),
            "correlation_id": correlation_id
        }

    except Exception as e:
        # Log processing error with correlation ID
        logger.error(
            "SMS webhook processing failed",
            extra={
                "correlation_id": correlation_id,
                "error": str(e),
                "from_number": getattr(sms_data, 'from_number', 'unknown')
            }
        )

        raise HTTPException(
            status_code=500,
            detail={
                "status": "error",
                "message": "Internal server error processing SMS webhook",
                "correlation_id": correlation_id
            }
        )


@router.post("/webhooks/email")
async def process_email_webhook(email_data: EmailWebhook, request: Request) -> Dict[str, Any]:
    """
    Process email webhook events with validation and logging.

    This endpoint validates incoming email webhook data using the EmailWebhook model,
    logs the event with correlation ID, and returns appropriate success/error responses.
    """
    correlation_id = str(uuid.uuid4())

    try:
        # Log the received email event with correlation ID (without PII)
        logger.info(
            "Email webhook received",
            extra={
                "correlation_id": correlation_id,
                "from_domain": email_data.from_email.split("@")[1],
                "to_domain": email_data.to_email.split("@")[1],
                "subject_length": len(email_data.subject),
                "is_transactional": email_data.is_transactional,
                "is_same_domain": email_data.is_same_domain,
                "timestamp": email_data.timestamp.isoformat()
            }
        )

        # Return success response
        return {
            "status": "success",
            "message": "Email webhook processed",
            "timestamp": datetime.utcnow().isoformat(),
            "correlation_id": correlation_id
        }

    except Exception as e:
        # Log processing error with correlation ID
        logger.error(
            "Email webhook processing failed",
            extra={
                "correlation_id": correlation_id,
                "error": str(e)
            }
        )

        raise HTTPException(
            status_code=500,
            detail={
                "status": "error",
                "message": "Internal server error processing email webhook",
                "correlation_id": correlation_id
            }
        )


@router.post("/webhooks/payment")
async def process_payment_webhook(payment_data: PaymentWebhook, request: Request) -> Dict[str, Any]:
    """
    Process payment webhook events with validation and logging.

    This endpoint validates incoming payment webhook data using the PaymentWebhook model,
    logs the event with correlation ID, and returns appropriate success/error responses.
    """
    correlation_id = str(uuid.uuid4())

    try:
        # Log the received payment event with correlation ID
        logger.info(
            "Payment webhook received",
            extra={
                "correlation_id": correlation_id,
                "event_type": payment_data.event_type,
                "amount": str(payment_data.amount),
                "currency": payment_data.currency,
                "customer_id": payment_data.customer_id,
                "timestamp": payment_data.timestamp.isoformat()
            }
        )

        # Return success response
        return {
            "status": "success",
            "message": "Payment webhook processed",
            "timestamp": datetime.utcnow().isoformat(),
            "correlation_id": correlation_id
        }

    except Exception as e:
        # Log processing error with correlation ID
        logger.error(
            "Payment webhook processing failed",
            extra={
                "correlation_id": correlation_id,
                "error": str(e),
                "customer_id": getattr(payment_data, 'customer_id', 'unknown')
            }
        )

        raise HTTPException(
            status_code=500,
            detail={
                "status": "error",
                "message": "Internal server error processing payment webhook",
                "correlation_id": correlation_id
            }
        )
