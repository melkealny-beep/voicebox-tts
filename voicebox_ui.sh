#!/bin/bash
# طلب النص من المستخدم عبر واجهة GUI بسيطة
TEXT=$(zenity --entry --title="Voicebox TTS" --text="اكتب النص اللي عاوزه ينطق:")

if [ ! -z "$TEXT" ]; then
    # إرسال النص للسيرفر (Docker)
    curl -s -X POST http://localhost:8100/tts \
      -H "Content-Type: application/json" \
      -d "{\"text\": \"$TEXT\"}" \
      --output /tmp/voice.wav
    
    # تشغيل الصوت
    aplay /tmp/voice.wav
fi
