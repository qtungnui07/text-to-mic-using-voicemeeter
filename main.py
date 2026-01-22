from gtts import gTTS
import os

tts = gTTS("Xin chào, tôi đang nói bằng mic ảo", lang="vi")
tts.save("voice.mp3")
os.system("start voice.mp3")
