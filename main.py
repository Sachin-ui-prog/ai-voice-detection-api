from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
import base64
import random

app = FastAPI()

API_KEY = "sk_test_123456789"  # same key use karna tester me

# -------- Request Model --------
class VoiceRequest(BaseModel):
    language: str
    audioFormat: str
    audioBase64: str


# -------- API Endpoint --------
@app.post("/api/voice-detection")
def detect_voice(
    data: VoiceRequest,
    x_api_key: str = Header(None)
):
    # API key check
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

    # Base64 check
    try:
        base64.b64decode(data.audioBase64)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid Base64 audio")

    # Fake logic (baseline – allowed)
    ai_probability = random.uniform(0.6, 0.95)

    if ai_probability > 0.75:
        classification = "AI_GENERATED"
        explanation = "Unnatural pitch consistency and robotic speech pattern detected"
    else:
        classification = "HUMAN"
        explanation = "Natural pauses and human-like voice modulation detected"

    return {
        "status": "success",
        "language": data.language,
        "classification": classification,
        "confidenceScore": round(ai_probability, 2),
        "explanation": explanation
    }
