from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from transformers import pipeline

app = FastAPI(
    title="Question Answering API",
    description="Using distilbert-base-cased-distilled-squad model",
)

class QAInput(BaseModel):
    question: str = Field(..., title="Question", min_length=2)
    context: str = Field(..., title="Context", min_length=10)

qa_pipeline = None

@app.on_event("startup")
async def load_model():
    # load model
    global qa_pipeline
    try:
        print("Loading model...")
        qa_pipeline = pipeline("question-answering", model="distilbert/distilbert-base-cased-distilled-squad")
        print("Model loaded successfully!")
    except Exception as e:
        print(f"Error: {e}")

@app.get("/")
async def root():
    return {
        "message": "Question Answering API is ready",
        "model": "distilbert/distilbert-base-cased-distilled-squad",
        "endpoints": ["/health", "/predict"]
    }

@app.get("/health")
async def health_check():
    if qa_pipeline is None:
        return {"status": "unhealthy", "reason": "Model not loaded"}
    return {"status": "healthy"}

@app.post("/predict")
async def predict(data: QAInput):
    if not data.question.strip() or not data.context.strip():
        raise HTTPException(status_code=400, detail="Question and context cannot be empty.")
    
    if qa_pipeline is None:
        raise HTTPException(status_code=503, detail="Model not loaded.")

    try:
        result = qa_pipeline(question=data.question, context=data.context)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")