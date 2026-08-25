import os
import torch
import torch.nn as nn

# 1. Define the exact structural skeleton expected by your app
class BrainModelSkeleton(nn.Module):
    def __init__(self):
        super().__init__()
        self.layer = nn.Linear(2, 1)

# 2. Instantiate the model structural skeleton
model = BrainModelSkeleton()

# 3. Manually force the model weights to clean numbers for easy tracking
with torch.no_grad():
    model.layer.weight.copy_(torch.tensor([[5.0, 10.0]]))
    model.layer.bias.copy_(torch.tensor([1.0]))

# 4. Create the target folder if you haven't already
os.makedirs("trained_model", exist_ok=True)

# 5. Save the dictionary weights directly inside the target folder
target_path = os.path.join("trained_model", "trained_weights.pt")
torch.save(model.state_dict(), target_path)

print(f"✅ Success! Your weights file has been generated at: {target_path}")
