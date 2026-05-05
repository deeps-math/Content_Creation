import subprocess
import os

OUTPUT_VIDEO = "final_video.mp4"


def create_video(images, audio_files):
    temp_videos = []

    print("\n🚀 Creating clips...\n")

    # ✅ STEP 1: Create individual clips
    for i, (img, audio) in enumerate(zip(images, audio_files)):
        temp_video = f"temp_{i}.mp4"

        print(f"🎬 Processing {img} + {audio}")

        cmd = [
            "ffmpeg",
            "-y",

            # 🔥 Force proper video frames from image
            "-loop", "1",
            "-framerate", "30",
            "-i", img,

            "-i", audio,

            # 🔥 Ensure stable video format
            "-vf", "fps=30,scale=512:512,format=yuv420p",

            "-c:v", "libx264",
            "-preset", "medium",
            "-tune", "stillimage",

            "-c:a", "aac",

            "-shortest",
            "-pix_fmt", "yuv420p",

            temp_video
        ]

        subprocess.run(cmd)
        temp_videos.append(temp_video)

    # ✅ STEP 2: Create concat file
    print("\n🧩 Creating concat file...\n")

    with open("concat.txt", "w") as f:
        for vid in temp_videos:
            f.write(f"file '{vid}'\n")

    # ✅ STEP 3: Merge clips (re-encode for compatibility)
    print("\n🚀 Merging final video...\n")

    cmd = [
        "ffmpeg",
        "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", "concat.txt",

        # 🔥 Re-encode to fix ALL player issues
        "-c:v", "libx264",
        "-preset", "medium",
        "-r", "30",
        "-g", "60",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",

        "-c:a", "aac",

        OUTPUT_VIDEO
    ]

    subprocess.run(cmd)

    print(f"\n✅ FINAL VIDEO CREATED: {OUTPUT_VIDEO}")