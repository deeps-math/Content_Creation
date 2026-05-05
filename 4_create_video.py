import os
from ffmpeg_video import create_video


IMAGE_FOLDER = "C:/Users/deepa/imageai/ComfyUI/output"
AUDIO_FOLDER = "audio"


def get_images(count):
    images = [f for f in os.listdir(IMAGE_FOLDER) if f.endswith(".png")]

    images = sorted(
        images,
        key=lambda x: os.path.getmtime(os.path.join(IMAGE_FOLDER, x))
    )

    images = images[-count:]
    return [os.path.join(IMAGE_FOLDER, i) for i in images]


def get_audio():
    files = [
        os.path.join(AUDIO_FOLDER, f)
        for f in os.listdir(AUDIO_FOLDER)
        if f.endswith(".mp3")
    ]
    return sorted(files)


if __name__ == "__main__":
    audio_files = get_audio()
    images = get_images(len(audio_files))

    print(f"🎧 {len(audio_files)} audio files")
    print(f"🖼 {len(images)} images")

    create_video(images, audio_files)

    print("✅ Video created: final_video.mp4")