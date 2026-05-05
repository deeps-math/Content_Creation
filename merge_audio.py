import subprocess
import os

def merge_audio():
    audio_folder = "audio"

    files = sorted([
        os.path.join(audio_folder, f)
        for f in os.listdir(audio_folder)
        if f.endswith(".mp3")
    ])

    with open("audio_list.txt", "w") as f:
        for file in files:
            f.write(f"file '{file}'\n")

    cmd = [
        "ffmpeg",
        "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", "audio_list.txt",
        "-c", "copy",
        "full_audio.mp3"
    ]

    subprocess.run(cmd)

    print("✅ full_audio.mp3 created")


if __name__ == "__main__":
    merge_audio()