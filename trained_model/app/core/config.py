import os

class Settings:
    PROJECT_NAME: str = "Production AI Inference Gateway"
    # Centralizes the path to your model file location
    MODEL_WEIGHTS_PATH: str = "trained_weights.pt"

settings = Settings()
