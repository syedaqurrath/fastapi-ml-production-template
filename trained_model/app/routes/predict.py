from fastapi import APIRouter, HTTPException
from app.models.schemas import InferenceInput, InferenceOutput
from app.services.model_service import model_service

# We use router.post instead of app.post here!
router = APIRouter(prefix="/predict", tags=["Inference"])

@router.post("/", response_model=InferenceOutput)
def get_prediction(payload: InferenceInput):
    try:
        score = model_service.run_inference(payload.feature1, payload.feature2)
        return {
            "raw_prediction_score": score,
            "status": "Success"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
