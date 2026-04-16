#Speech to text
import json
import whisper


model = whisper.load_model("tiny")

result = model.transcribe(
    "audios/03_lambda_functions.mp3",
    language="hi",
    task="translate"
)

chunks = []
for segment in result["segments"]:
    chunks.append({"start" : segment["start"], "end": segment["end"], "text": segment["text"]})
print(chunks)

with open("output.json", "w") as f:
    json.dump(chunks, f)