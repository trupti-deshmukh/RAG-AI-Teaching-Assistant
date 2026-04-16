# convert videos to mp3
# convert videos to mp3 (SAFE & SIMPLE)

import os
import subprocess

VIDEO_DIR = "Videos"
AUDIO_DIR = "audios"

os.makedirs(AUDIO_DIR, exist_ok=True)

for file in os.listdir(VIDEO_DIR):
    if not file.lower().endswith(".mp4"):
        continue

    input_path = os.path.join(VIDEO_DIR, file)

    # remove extension
    base_name = os.path.splitext(file)[0]

    # clean filename (no spaces, safe for ffmpeg)
    safe_name = base_name.replace(" ", "_")

    output_path = os.path.join(AUDIO_DIR, f"{safe_name}.mp3")

    print(f"Converting: {file}")

    subprocess.run([
        "ffmpeg",
        "-y",
        "-i", input_path,
        output_path
    ])

print("✅ All videos converted successfully")

    

      
