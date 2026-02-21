from fastapi import FastAPI
from fastapi.responses import FileResponse
import subprocess
import os

app = FastAPI()

@app.post("/tts")
async def tts(data: dict):
    text = data.get("text", "Hello from Voicebox")
    output = "output.wav"
    # مسار المحرك والموديل جوه الكونتينر
    cmd = f'echo "{text}" | ./piper/piper --model models/en_US-lessac-medium.onnx --output_file {output}'
    subprocess.run(cmd, shell=True)
    return FileResponse(output)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8100)
