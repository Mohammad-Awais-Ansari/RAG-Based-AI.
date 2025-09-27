import whisper

model = whisper.load_model("large-v2")
result = model.transcribe(audio = "audios/5_Image, Lists, and Tables in HTML  Sigma Web Development Course.mp3",
                          language = "hi",
                          task = "translate")

print(result["text"])