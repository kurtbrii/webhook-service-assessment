from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.core.config import settings
from app.core.logging import setup_logging, get_logger
from app.api.routes import router

# Set up logging
setup_logging()
logger = get_logger(__name__)

# Create FastAPI app
app = FastAPI(
    title="Webhook Service",
    description="A service for processing various webhook events",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(router, prefix="/api/v1")


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """
    Handle validation errors for malformed JSON requests and invalid data.

    This handler converts FastAPI validation errors into standardized 400 responses
    with correlation IDs for tracking.
    """
    import uuid

    correlation_id = str(uuid.uuid4())

    # Log validation error with correlation ID
    logger.warning(
        "Validation failed",
        extra={
            "correlation_id": correlation_id,
            "validation_errors": exc.errors(),
            "path": str(request.url.path)
        }
    )

    # Extract validation error details
    error_details = []
    for error in exc.errors():
        error_details.append({
            "field": ".".join(str(x) for x in error["loc"]),
            "message": error["msg"],
            "type": error["type"]
        })

    return JSONResponse(
        status_code=400,
        content={
            "status": "error",
            "message": "Invalid webhook data",
            "correlation_id": correlation_id,
            "errors": error_details
        }
    )


@app.get("/")
async def root() -> dict[str, str]:
    """Root endpoint to verify service is running"""
    return {"message": "Webhook Service is running"}


@app.get("/health")
async def health_check() -> dict[str, str]:
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
