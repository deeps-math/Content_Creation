import subprocess
import whisper


# ✅ STEP 3 — Generate subtitles from audio
def generate_srt(audio_file, output_srt):
    print("🧠 Generating subtitles...")

    model = whisper.load_model("base")  # you can use "small" for better accuracy
    result = model.transcribe(audio_file)

    def format_time(t):
        hrs = int(t // 3600)
        mins = int((t % 3600) // 60)
        secs = int(t % 60)
        ms = int((t - int(t)) * 1000)
        return f"{hrs:02}:{mins:02}:{secs:02},{ms:03}"

    with open(output_srt, "w", encoding="utf-8") as f:
        for i, segment in enumerate(result["segments"]):
            start = format_time(segment["start"])
            end = format_time(segment["end"])
            text = segment["text"].strip()

            f.write(f"{i+1}\n")
            f.write(f"{start} --> {end}\n")
            f.write(f"{text}\n\n")

    print(f"✅ Subtitle created: {output_srt}")


# ✅ STEP 4 — Burn subtitles into video
def add_subtitles(video_input, subtitle_file, output_video):
    print("🎬 Adding captions to video...")

    cmd = [
        "ffmpeg",
        "-y",
        "-i", video_input,

        # 🔥 Caption styling (you can tweak this)
        "-vf",
        "subtitles=" + subtitle_file +
        ":force_style='Fontsize=24,PrimaryColour=&Hffffff&,OutlineColour=&H000000&,BorderStyle=3'",

        "-c:a", "copy",
        output_video
    ]

    subprocess.run(cmd)

    print(f"✅ Final video with captions: {output_video}")


# 🚀 RUN EVERYTHING
if __name__ == "__main__":
    # 👉 CHANGE THIS if needed
    AUDIO_FILE = "full_audio.mp3"   # merged audio (recommended)
    VIDEO_FILE = "final_video.mp4"

    SRT_FILE = "subs.srt"
    OUTPUT_VIDEO = "final_with_captions.mp4"

    # Step 3
    generate_srt(AUDIO_FILE, SRT_FILE)

    # Step 4
    add_subtitles(VIDEO_FILE, SRT_FILE, OUTPUT_VIDEO)