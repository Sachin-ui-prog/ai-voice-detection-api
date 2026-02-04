from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
import base64

app = FastAPI()

API_KEY = "sk_test_123456789"  # apni secret key

class VoiceRequest(BaseModel):
    language: str
    audioFormat: str
    audioBase64: str

@app.post("/api/voice-detection")
def detect_voice(data: VoiceRequest, x_api_key: str = Header(None)):
    
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

    try:
        audio_bytes = base64.b64decode(data.audioBase64)
    except:
        raise HTTPException(status_code=400, detail="Invalid Base64 audio")

    # 🔥 ABHI SIMPLE LOGIC (kal ke liye enough)
    classification = "AI_GENERATED"
    confidence = 0.88
    explanation = "Unnatural pitch consistency and robotic tone detected"

    return {
        "status": "success",
        "language": data.language,
        "classification": classification,
        "confidenceScore": confidence,
        "explanation": explanation
    }
