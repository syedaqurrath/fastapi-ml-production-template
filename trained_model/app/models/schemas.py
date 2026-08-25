from pydantic import BaseModel

class InferenceInput(BaseModel):
    feature1: float
    feature2: float

class InferenceOutput(BaseModel):
    raw_prediction_score: float
    status: str
