FROM python:3.10-slim

# تثبيت الأدوات الأساسية
RUN apt-get update && apt-get install -y wget ffmpeg && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# تحميل محرك Piper (نسخة اللاب توب amd64)
RUN wget https://github.com/rhasspy/piper/releases/download/v1.2.0/piper_amd64.tar.gz     && tar -xf piper_amd64.tar.gz

# تحميل الموديل الصوتي
RUN mkdir -p models && cd models     && wget https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx     && wget https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx.json

# تثبيت مكتبات بايثون
RUN pip install fastapi uvicorn

COPY . .

CMD ["python", "main.py"]
