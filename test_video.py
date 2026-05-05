import os
from ffmpeg_video import create_video

# 👉 Path to ComfyUI output
IMAGE_FOLDER = "C:/Users/deepa/imageai/ComfyUI/output"


def get_latest_images(folder, count):
    images = [
        os.path.join(folder, f)
        for f in os.listdir(folder)
        if f.endswith(".png")
    ]

    # ✅ Sort by filename (IMPORTANT FIX)
    images = sorted(images)

    return images[-count:]


def get_audio_files():
    audio_folder = "audio"

    files = [
        os.path.join(audio_folder, f)
        for f in os.listdir(audio_folder)
        if f.endswith(".mp3")
    ]

    return sorted(files)


if __name__ == "__main__":
    audio_files = get_audio_files()

    print(f"🎧 Found {len(audio_files)} audio files")

    if not audio_files:
        print("❌ No audio files found")
        exit()

    images = get_latest_images(IMAGE_FOLDER, len(audio_files))

    print(f"🖼 Using {len(images)} images")

    # 🔍 DEBUG (VERY IMPORTANT)
    print("\nIMAGES USED:")
    for img in images:
        print(img)

    print("\nAUDIO USED:")
    for aud in audio_files:
        print(aud)

    if not images:
        print("❌ No images found")
        exit()

    create_video(images, audio_files)