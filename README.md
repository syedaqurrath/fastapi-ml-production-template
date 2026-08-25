# FastAPI ML Production Template

A production-ready FastAPI inference gateway for serving machine learning models with a built-in neural network example.

![FastAPI](https://img.shields.io/badge/FastAPI-0.128.0-green)
![PyTorch](https://img.shields.io/badge/PyTorch-2.13.0-red)
![Python](https://img.shields.io/badge/Python-3.14+-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Overview

This project provides a production-ready template for deploying machine learning models as REST APIs using FastAPI. It includes:

- ✅ **FastAPI REST API** with automatic OpenAPI documentation
- ✅ **PyTorch Model Integration** for inference
- ✅ **Async/Sync Support** for high-performance requests
- ✅ **Input Validation** using Pydantic models
- ✅ **Docker Support** for containerized deployment
- ✅ **Error Handling** with proper HTTP status codes
- ✅ **Model Singleton Pattern** for efficient memory usage

## Project Structure

```
fastapi-ml-production-template/
├── trained_model/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                  # FastAPI application entry point
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   └── config.py            # Application configuration
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── schemas.py           # Pydantic request/response schemas
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   └── predict.py           # Prediction endpoints
│   │   └── services/
│   │       ├── __init__.py
│   │       └── model_service.py     # Model loading & inference logic
│   ├── trained_weights.pt           # Pre-trained model weights
│   └── Dockerfile                   # Docker configuration
├── make_weights.py                  # Script to generate model weights
├── requirements.txt                 # Python dependencies
└── README.md                         # This file
```

## Quick Start

### Prerequisites

- Python 3.8+
- pip or conda

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/syedaqurrath/fastapi-ml-production-template.git
   cd fastapi-ml-production-template
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate model weights (if needed)**
   ```bash
   python make_weights.py
   ```

4. **Run the server**
   ```bash
   cd trained_model
   python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
   ```

5. **Access the API**
   - **Swagger UI**: http://127.0.0.1:8000/docs
   - **ReDoc**: http://127.0.0.1:8000/redoc
   - **OpenAPI JSON**: http://127.0.0.1:8000/openapi.json

## API Endpoints

### POST /predict/

Get predictions from the trained model.

**Request Body:**
```json
{
  "feature1": 2.5,
  "feature2": 3.0
}
```

**Response (200 OK):**
```json
{
  "raw_prediction_score": 43.5,
  "status": "Success"
}
```

**Error Response (422 Validation Error):**
```json
{
  "detail": [
    {
      "loc": ["body", "feature1"],
      "msg": "value is not a valid number",
      "type": "type_error.number"
    }
  ]
}
```

## Example Usage

### Using curl
```bash
curl -X POST "http://127.0.0.1:8000/predict/" \
  -H "Content-Type: application/json" \
  -d '{"feature1": 2.5, "feature2": 3.0}'
```

### Using Python requests
```python
import requests

url = "http://127.0.0.1:8000/predict/"
payload = {"feature1": 2.5, "feature2": 3.0}

response = requests.post(url, json=payload)
print(response.json())
# Output: {"raw_prediction_score": 43.5, "status": "Success"}
```

### Using Python httpx (async)
```python
import httpx
import asyncio

async def predict():
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://127.0.0.1:8000/predict/",
            json={"feature1": 2.5, "feature2": 3.0}
        )
        return response.json()

result = asyncio.run(predict())
```

## Model Architecture

The default model is a simple neural network:

```
Input Layer: 2 features
    ↓
Linear Layer (2 → 1)
    ↓
Output: 1 score
```

**Pre-trained Weights:**
- Weight: `[5.0, 10.0]`
- Bias: `1.0`

**Prediction Formula:**
```
output = feature1 × 5.0 + feature2 × 10.0 + 1.0
```

## Configuration

Edit `trained_model/app/core/config.py` to customize:

```python
class Settings:
    PROJECT_NAME: str = "Production AI Inference Gateway"
    MODEL_WEIGHTS_PATH: str = "trained_weights.pt"
```

## Docker Deployment

### Build Docker Image
```bash
cd trained_model
docker build -t fastapi-ml:latest .
```

### Run Docker Container
```bash
docker run -p 8000:8000 fastapi-ml:latest
```

## Dependencies

- **fastapi** - Web framework
- **uvicorn** - ASGI server
- **pydantic** - Data validation
- **torch** - Deep learning framework
- **numpy** - Numerical computing

See `requirements.txt` for full list.

## Testing

### Run API tests
```bash
# Test with feature1=2.5, feature2=3.0
python -c "
import requests
url = 'http://127.0.0.1:8000/predict/'
response = requests.post(url, json={'feature1': 2.5, 'feature2': 3.0})
print(response.json())
"
```

### Generate model weights for testing
```bash
python make_weights.py
```

## Project Features

- 🚀 **High Performance**: Async request handling with Uvicorn
- 📚 **Auto Documentation**: Interactive Swagger UI & ReDoc
- ✔️ **Input Validation**: Type-safe requests with Pydantic
- 🔒 **Error Handling**: Proper HTTP status codes and error messages
- 🧠 **Model Loading**: Efficient singleton pattern for memory management
- 📦 **Containerization**: Ready-to-deploy Dockerfile
- 🔧 **Modular Design**: Easy to extend with new endpoints and models

## Extending the Project

### Adding New Endpoints

Edit `trained_model/app/routes/predict.py`:

```python
@router.post("/batch_predict", response_model=list)
def batch_predict(payloads: list[InferenceInput]):
    results = []
    for payload in payloads:
        score = model_service.run_inference(payload.feature1, payload.feature2)
        results.append({"score": score})
    return results
```

### Loading Your Own Model

1. Replace `trained_weights.pt` with your model weights
2. Update the `BrainModelSkeleton` class in `model_service.py` to match your architecture
3. Restart the server

### Adding Health Check Endpoint

```python
@app.get("/health")
def health_check():
    return {"status": "healthy", "model_loaded": model_service.model is not None}
```

## Performance Tips

1. **Use production ASGI server**: Replace `--reload` with proper uvicorn config
   ```bash
   uvicorn app.main:app --workers 4 --host 0.0.0.0 --port 8000
   ```

2. **Enable GPU acceleration**: Ensure PyTorch uses CUDA if available
   ```python
   device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
   ```

3. **Monitor memory usage**: Use model singleton pattern (already implemented)

4. **Add caching**: For repeated predictions with same input

## Troubleshooting

### ModuleNotFoundError: No module named 'torch'
```bash
pip install torch
```

### Connection refused on localhost:8000
Ensure server is running:
```bash
cd trained_model
python -m uvicorn app.main:app --reload
```

### Model file not found
Check that `trained_weights.pt` exists in the `trained_model/` directory or generate it:
```bash
python make_weights.py
```

## API Response Examples

### Successful Prediction
```json
{
  "raw_prediction_score": 43.5,
  "status": "Success"
}
```

### Validation Error (Invalid Input)
```json
{
  "detail": [
    {
      "loc": ["body", "feature1"],
      "msg": "value is not a valid number",
      "type": "type_error.number"
    }
  ]
}
```

### Server Error
```json
{
  "detail": "Model inference failed"
}
```

## Environment Variables

Set custom configuration via environment:

```bash
export MODEL_PATH="path/to/weights.pt"
export HOST="0.0.0.0"
export PORT="8000"
```

## License

MIT License - see LICENSE file for details

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Support

For issues and questions:
- 📧 Email: syedaqurrath@example.com
- 🐛 GitHub Issues: https://github.com/syedaqurrath/fastapi-ml-production-template/issues

## Changelog

### v1.0.0
- Initial release
- Basic model inference endpoint
- Swagger UI documentation
- Docker support

## Authors

- **Syeda Qurrath** - Initial implementation

## Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- Model inference using [PyTorch](https://pytorch.org/)
- API server powered by [Uvicorn](https://www.uvicorn.org/)
