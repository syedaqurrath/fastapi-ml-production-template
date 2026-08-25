from fastapi import FastAPI
from app.core.config import settings
from app.routes import predict
from app.services.model_service import model_service

app = FastAPI(title=settings.PROJECT_NAME)

@app.on_event("startup")
def boot_infrastructure():
    # Load model weights strictly once globally on runtime startup
    model_service.load_model()

# Include the modular prediction sub-routes inside our main app tree
app.include_router(predict.router)
