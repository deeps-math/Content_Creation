import requests
import json
import time
import os

COMFY_URL = "http://127.0.0.1:8188"


def load_workflow(path="workflow.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def update_prompt(workflow, prompt):
    for node_id, node in workflow.items():

        if not isinstance(node, dict):
            continue

        if node.get("class_type") == "CLIPTextEncode":
            text = node.get("inputs", {}).get("text", "")

            # update ONLY positive prompt
            if "watermark" not in text.lower() and "text" not in text.lower():
                node["inputs"]["text"] = prompt

    return workflow


def queue_prompt(workflow):
    response = requests.post(f"{COMFY_URL}/prompt", json={"prompt": workflow})
    return response.json()


def wait_for_image(output_folder, before_count):
    """Wait until new image appears"""
    while True:
        files = [f for f in os.listdir(output_folder) if f.endswith(".png")]

        if len(files) > before_count:
            return

        time.sleep(1)


def generate_image(prompt):
    output_folder = "C:/Users/deepa/imageai/ComfyUI/output"

    before = len([f for f in os.listdir(output_folder) if f.endswith(".png")])

    workflow = load_workflow()
    workflow = update_prompt(workflow, prompt)

    queue_prompt(workflow)

    print("⏳ Waiting for image...")
    wait_for_image(output_folder, before)


def script_to_prompts(script):
    lines = [l.strip() for l in script.split("\n") if l.strip()]

    return [
        f"cinematic, emotional, moody lighting, high detail: {line}"
        for line in lines
    ]

def generate_images(script):
    output_folder = "C:/Users/deepa/imageai/ComfyUI/output"

    before_images = get_images_before(output_folder)

    prompts = script_to_prompts(script)

    for i, prompt in enumerate(prompts):
        print(f"\n🎨 Generating image {i+1}...")
        generate_image(prompt)

    # wait until all images are created
    while True:
        after_images = get_images_before(output_folder)
        new_images = list(after_images - before_images)

        if len(new_images) >= len(prompts):
            print("✅ All images generated")
            return sorted(new_images)

        time.sleep(1)
def get_images_before(folder):
    return set(f for f in os.listdir(folder) if f.endswith(".png"))