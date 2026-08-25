import os
import torch
import torch.nn as nn

class BrainModelSkeleton(nn.Module):
    def __init__(self):
        super().__init__()
        self.layer = nn.Linear(2, 1)

model = BrainModelSkeleton()

with torch.no_grad():
    model.layer.weight.copy_(torch.tensor([[5.0, 10.0]]))
    model.layer.bias.copy_(torch.tensor([1.0]))

os.makedirs("trained_model", exist_ok=True)
target_path = os.path.join("trained_model", "trained_weights.pt")
torch.save(model.state_dict(), target_path)
print(f"Success! Weights generated at: {target_path}")