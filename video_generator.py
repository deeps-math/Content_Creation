import os

# ✅ Ensure ffmpeg is found
os.environ["IMAGEIO_FFMPEG_EXE"] = "C:/ffmpeg-8.1-essentials_build/bin/ffmpeg.exe"

from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips
from PIL import Image

# 👉 Path to your generated images
OUTPUT_FOLDER = "C:/Users/deepa/imageai/ComfyUI/output"


# 🔥 FIX: Convert PNG → proper RGB JPG
def prepare_image(input_path, output_path):
    try:
        img = Image.open(input_path).convert("RGB")  # KEY FIX
        img.save(output_path, "JPEG")
        print(f"✅ Converted: {input_path} → {output_path}")
    except Exception as e:
        print(f"❌ Error converting image: {e}")


def create_video(images, audio_files):
    clips = []

    temp_folder = "temp_images"
    os.makedirs(temp_folder, exist_ok=True)

    for i, (img, audio) in enumerate(zip(images, audio_files)):

        img_path = os.path.join(OUTPUT_FOLDER, img)
        temp_img = os.path.join(temp_folder, f"img_{i}.jpg")

        print(f"Processing: {img_path} + {audio}")

        if not os.path.exists(img_path):
            print(f"❌ Image not found: {img_path}")
            continue

        if not os.path.exists(audio):
            print(f"❌ Audio not found: {audio}")
            continue

        # 🔥 Convert image properly
        prepare_image(img_path, temp_img)

        if not os.path.exists(temp_img):
            print(f"❌ Temp image not created: {temp_img}")
            continue

        try:
            audio_clip = AudioFileClip(audio)

            clip = (
                ImageClip(temp_img)
                .set_duration(audio_clip.duration)
                .set_audio(audio_clip)
                .resize((720, 1280))  # 📱 vertical format for shorts
            )

            clips.append(clip)

        except Exception as e:
            print(f"❌ Error creating clip: {e}")

    if not clips:
        print("❌ No clips created")
        return

    print("🎬 Combining clips...")

    final = concatenate_videoclips(clips, method="compose")

    print("🚀 Writing final video...")

    final.write_videofile(
        "final_video.mp4",
        fps=24,
        codec="libx264",
        audio_codec="aac"
    )

    print("✅ Final video created: final_video.mp4")