5# === sentiment_api_combined.py ===

# 🚀 Import libraries
from fastapi import FastAPI, Request
from pydantic import BaseModel
from datetime import datetime
import uuid

# 💬 Import sentiment model from transformers
from transformers import pipeline

# 🧠 Load sentiment-analysis model
sentiment_pipeline = pipeline("sentiment-analysis")

# 🔍 Define model logic
def analyze_sentiment(text: str):
    result = sentiment_pipeline(text)[0]
    return result['label'], round(result['score'], 3)

# 🚀 Initialize FastAPI app
app = FastAPI(title="Sentiment Analysis API", version="1.0")

# 📝 Request schema
class ReviewRequest(BaseModel):
    review: str

# ✅ Root endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to the Sentiment Analysis API!"}

# 🔄 Sentiment prediction endpoint
@app.post("/predict")
def predict_sentiment(data: ReviewRequest, request: Request):
    label, score = analyze_sentiment(data.review)
    return {
        "label": label,
        "score": score,
        "timestamp": datetime.utcnow().isoformat(),
        "request_id": str(uuid.uuid4()),
        "client_host": request.client.host
    }
 # ✅ To run locally:
# pip install fastapi uvicorn transformers torch
# uvicorn sentiment_api_combined:app --reload