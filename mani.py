import os
import asyncio
import subprocess
from fastapi import FastAPI, HTTPException, status
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field, field_validator
from contextlib import asynccontextmanager

# مسارات الملفات داخل الحاوية
PIPER_PATH = "./piper/piper"
MODEL_PATH = "models/en_US-lessac-medium.onnx"

@asynccontextmanager
async def lifespan(app: FastAPI):
    # التأكد من وجود Piper والموديل عند التشغيل
    if not os.path.exists(PIPER_PATH) or not os.path.exists(MODEL_PATH):
        print("CRITICAL: Piper or Model not found!")
    yield
    # Cleanup: مسح ملفات الصوت القديمة عند إغلاق السيرفر
    if os.path.exists("speech.wav"):
        os.remove("speech.wav")

app = FastAPI(lifespan=lifespan)

class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=2000)
    speed: float = Field(1.0, ge=0.5, le=2.0)

@app.get("/health")
async def health_check():
    if os.path.exists(PIPER_PATH) and os.path.exists(MODEL_PATH):
        return {"status": "ready"}
    raise HTTPException(status_code=503, detail="Service Unavailable")

def run_piper(text: str, speed: float):
    output = "speech.wav"
    length_scale = 1.0 / speed
    cmd = f'echo "{text}" | {PIPER_PATH} --model {MODEL_PATH} --output_file {output} --length_scale {length_scale}'
    subprocess.run(cmd, shell=True, check=True)
    return output

@app.post("/tts")
async def text_to_speech(request: TTSRequest):
    try:
        # تشغيل Piper في Executor عشان ميبوظش أداء السيرفر
        loop = asyncio.get_event_loop()
        output_file = await loop.run_in_executor(None, run_piper, request.text, request.speed)
        return FileResponse(output_file, media_type="audio/wav")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
