from fastapi import FastAPI
from app.core.config import settings
from app.routes import predict
from app.services.model_service import model_service

app = FastAPI(title=settings.PROJECT_NAME)

@app.on_event("startup")
def boot_infrastructure():
    # Load model weights strictly once globally on runtime startup
    model_service.load_model()

@app.get("/")
def welcome():
    """Welcome endpoint with API information."""
    return {
        "message": "Welcome to Production AI Inference Gateway",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "predict": "POST /predict/",
            "health": "GET /health/"
        }
    }

@app.get("/health/")
def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "model_loaded": model_service.model is not None,
        "service": settings.PROJECT_NAME
    }

# Include the modular prediction sub-routes inside our main app tree
app.include_router(predict.router)
