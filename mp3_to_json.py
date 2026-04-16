import json
import whisper
import os

model = whisper.load_model("tiny")

audios = os.listdir("audios")

os.makedirs("jsons", exist_ok=True)

for audio in audios:
    if "_" not in audio:
        continue

    number = audio.split("_")[0]
    title = audio.split("_")[1]

    print(f"Processing: {audio}")

    result = model.transcribe(
        audio=f"audios/{audio}",
        language="hi",
        task="translate",
        word_timestamps=False
    )

    chunks = []
    for segment in result["segments"]:
        chunks.append({
            "number": number,
            "title": title,
            "start": segment["start"],
            "end": segment["end"],
            "text": segment["text"]
        })

    chunks_with_metadata = {
        "audio_file": audio,
        "full_text": result["text"],
        "chunks": chunks
    }

    with open(f"jsons/{audio}.json", "w", encoding="utf-8") as f:
        json.dump(chunks_with_metadata, f, indent=2, ensure_ascii=False)

# import json
# import whisper
# import os


# model = whisper.load_model("tiny")

# audios = os.listdir("audios")

# for audio in audios:
#     if("_" in audio):

#                 number = audio.split("_")[0]
#                 title = audio.split("_")[1]
#                 print(number, title)
#                 result = model.transcribe(audio = f"audios/{audio}", 
#                         language="hi",
#                         task="translate",
#                         word_timestamps=False  )
    
# chunks = []
# for segment in result["segments"]:
#     chunks.append({"number": number, "title": title, "start" : segment["start"], "end": segment["end"], "text": segment["text"]})
# print(chunks)

# chunks_with_metadata = {"chunks": chunks, "text": result["text"]}

# with open(f"jsons/{audio}.json", "w") as f:
#     json.dump(chunks_with_metadata, f)
