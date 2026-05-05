import os
import json
import uuid
import time
import requests
import subprocess
import textwrap
import asyncio
import edge_tts


# ---------------------------
# CONFIG
# ---------------------------
SCRIPT_FILE = "script.txt"
WORKFLOW_FILE = "workflow.json"
OUTPUT_IMAGE = "bg.png"
OUTPUT_AUDIO = "voice.mp3"
FINAL_VIDEO = "final_video.mp4"


# ---------------------------
# LOAD SCRIPT
# ---------------------------
def load_script():
    if not os.path.exists(SCRIPT_FILE):
        print("❌ script.txt not found")
        exit()

    with open(SCRIPT_FILE, "r", encoding="utf-8") as f:
        return f.read().strip()


# ---------------------------
# GENERATE IMAGE (COMFYUI)
# ---------------------------
def generate_image(script_text):
    print("\n🎨 Generating image using workflow.json...\n")

    if not os.path.exists(WORKFLOW_FILE):
        print("❌ workflow.json not found")
        exit()

    # Load workflow
    with open(WORKFLOW_FILE, "r", encoding="utf-8") as f:
        workflow = json.load(f)

    # Inject prompt into ALL text nodes
    for node in workflow.values():
        if "inputs" in node and "text" in node["inputs"]:
            node["inputs"]["text"] = f"""
{script_text}

cinematic, emotional, dark tones, minimal, empty space for text, 4k
"""

    prompt_id = str(uuid.uuid4())

    # Send to ComfyUI
    response = requests.post(
        "http://127.0.0.1:8188/prompt",
        json={"prompt": workflow, "client_id": prompt_id}
    ).json()

    print("⏳ Waiting for image generation...")

    # Wait + fetch result
    while True:
        history = requests.get(
            f"http://127.0.0.1:8188/history/{prompt_id}"
        ).json()

        if prompt_id in history:
            outputs = history[prompt_id]["outputs"]

            for node_id in outputs:
                for img in outputs[node_id].get("images", []):
                    filename = img["filename"]
                    subfolder = img["subfolder"]

                    image_url = f"http://127.0.0.1:8188/view?filename={filename}&subfolder={subfolder}"
                    img_data = requests.get(image_url).content

                    with open(OUTPUT_IMAGE, "wb") as f:
                        f.write(img_data)

                    print("✅ Image saved as", OUTPUT_IMAGE)
                    return

        time.sleep(1)


# ---------------------------
# GENERATE AUDIO (FULL)
# ---------------------------
def generate_audio(script_text):
    print("\n🎙 Generating full audio...\n")

    async def run():
        communicate = edge_tts.Communicate(script_text, "en-US-JennyNeural")
        await communicate.save(OUTPUT_AUDIO)

    asyncio.run(run())

    print("✅ Audio saved as", OUTPUT_AUDIO)


# ---------------------------
# CREATE VIDEO
# ---------------------------
def create_video(script_text):
    print("\n🎬 Creating final video...\n")

    wrapped = "\n".join(textwrap.wrap(script_text, width=35))
    wrapped = wrapped.replace(":", "\\:").replace("'", "\\'")

    cmd = [
        "ffmpeg",
        "-y",
        "-loop", "1",
        "-i", OUTPUT_IMAGE,
        "-i", OUTPUT_AUDIO,
        "-vf",
        f"drawtext=text='{wrapped}':"
        "fontcolor=white:"
        "fontsize=42:"
        "x=(w-text_w)/2:"
        "y=(h-text_h)/2:"
        "box=1:"
        "boxcolor=black@0.5:"
        "boxborderw=20",
        "-c:v", "libx264",
        "-tune", "stillimage",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        FINAL_VIDEO
    ]

    subprocess.run(cmd)

    print("\n✅ DONE:", FINAL_VIDEO)


# ---------------------------
# MAIN PIPELINE
# ---------------------------
if __name__ == "__main__":

    print("\n🚀 ONE CLICK SHORT GENERATOR\n")

    script = load_script()

    print("\n📝 SCRIPT:\n")
    print(script)

    input("\n👉 Press ENTER to generate image...")

    generate_image(script)

    input("\n👉 Press ENTER to generate audio...")

    generate_audio(script)

    input("\n👉 Press ENTER to create video...")

    create_video(script)