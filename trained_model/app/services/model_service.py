import torch
import torch.nn as nn
from app.core.config import settings

# Structural skeleton matching our trained artifact
class BrainModelSkeleton(nn.Module):
    def __init__(self):
        super().__init__()
        self.layer = nn.Linear(2, 1)
    
    def forward(self, x):
        return self.layer(x)

class ModelService:
    def __init__(self):
        self.model = None

    def load_model(self):
        """Deserializes the weights from disk and maps them to the structure."""
        self.model = BrainModelSkeleton()
        loaded_recipe = torch.load(settings.MODEL_WEIGHTS_PATH)
        self.model.load_state_dict(loaded_recipe)
        self.model.eval()

    def run_inference(self, f1: float, f2: float) -> float:
        """Processes raw parameters and executes a matrix calculation."""
        input_tensor = torch.tensor([[f1, f2]])
        with torch.no_grad():
            output = self.model(input_tensor)
        return output.item()

# Singleton instance used globally by the web workers
model_service = ModelService()
