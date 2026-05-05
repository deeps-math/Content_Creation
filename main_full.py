import os
from ffmpeg_video import create_video
from merge_audio import merge_audio
from add_captions import generate_srt, add_subtitles


# 👉 CONFIG
IMAGE_FOLDER = "C:/Users/deepa/imageai/ComfyUI/output"
AUDIO_FOLDER = "audio"

FINAL_VIDEO = "final_video.mp4"
FULL_AUDIO = "full_audio.mp3"
SRT_FILE = "subs.srt"
FINAL_OUTPUT = "final_with_captions.mp4"


# 👉 Get latest images
def get_latest_images(folder, count):
    images = [f for f in os.listdir(folder) if f.endswith(".png")]

    images = sorted(
        images,
        key=lambda x: os.path.getmtime(os.path.join(folder, x))
    )

    images = images[-count:]

    return [os.path.join(folder, img) for img in images]


# 👉 Get audio files
def get_audio_files():
    files = [
        os.path.join(AUDIO_FOLDER, f)
        for f in os.listdir(AUDIO_FOLDER)
        if f.endswith(".mp3")
    ]
    return sorted(files)


# 🚀 MAIN PIPELINE
if __name__ == "__main__":

    print("\n🚀 STARTING FULL PIPELINE\n")

    # STEP 1 — Load audio
    audio_files = get_audio_files()
    print(f"🎧 Found {len(audio_files)} audio files")

    if not audio_files:
        print("❌ No audio found")
        exit()

    # STEP 2 — Load images
    images = get_latest_images(IMAGE_FOLDER, len(audio_files))
    print(f"🖼 Using {len(images)} images")

    if not images:
        print("❌ No images found")
        exit()

    # STEP 3 — Create video
    print("\n🎬 Creating video...")
    create_video(images, audio_files)

    # STEP 4 — Merge audio
    print("\n🎧 Merging audio...")
    merge_audio()

    # STEP 5 — Generate subtitles
    print("\n🧠 Generating subtitles...")
    generate_srt(FULL_AUDIO, SRT_FILE)

    # STEP 6 — Add captions
    print("\n🎬 Adding captions...")
    add_subtitles(FINAL_VIDEO, SRT_FILE, FINAL_OUTPUT)

    print("\n✅ DONE! FINAL OUTPUT:", FINAL_OUTPUT)