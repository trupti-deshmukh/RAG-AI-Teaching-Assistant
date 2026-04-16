import yt_dlp
import whisper
import json
import os
import pandas as pd

def download_youtube_audio(youtube_url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': 'youtube_audio.%(ext)s',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([youtube_url])
    return "youtube_audio.mp3"

def transcribe_to_rag_format(audio_file, video_title):
    model = whisper.load_model("base")
    print("Transcribing YouTube video... Please wait.")
    
    # This gives us the text AND the timestamps
    result = model.transcribe(audio_file)
    
    # Formatting it exactly like Harry's 'mp3_to_json.py'
    data = {
        "title": video_title,
        "chunks": []
    }
    
    for i, segment in enumerate(result['segments']):
        data["chunks"].append({
            "number": i,
            "start": segment['start'],
            "end": segment['end'],
            "text": segment['text']
        })
    
    # Save it to your jsons folder
    os.makedirs("jsons", exist_ok=True)
    filename = f"jsons/{video_title.replace(' ', '_')}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    
    return filename

# --- Execution ---
url = "YOUR_YOUTUBE_URL_HERE"
video_name = "My_Youtube_Lecture" # Give it a title

audio_path = download_youtube_audio(url)
json_path = transcribe_to_rag_format(audio_path, video_name)

print(f"--- Success! ---")
print(f"Data saved to {json_path}. Now run your Embedding script!")