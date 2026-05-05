import json
from generator import ask_llama
from prompts import script_prompt, title_prompt, hashtag_prompt, description_prompt

if __name__ == "__main__":
    topic = input("Enter topic: ")

    print("\n🎬 Generating Script...\n")
    script = ask_llama(script_prompt(topic))

    print("\n🔥 Title...\n")
    title = ask_llama(title_prompt(topic))

    print("\n📢 Hashtags...\n")
    hashtags = ask_llama(hashtag_prompt(topic))

    print("\n📝 Description...\n")
    description = ask_llama(description_prompt(topic))

    # 👉 Save script in TXT
    with open("script.txt", "w", encoding="utf-8") as f:
        f.write(script)

    # 👉 Save meta info in TXT
    with open("meta.txt", "w", encoding="utf-8") as f:
        f.write(f"Title:\n{title}\n\nDescription:\n{description}\n\nHashtags:\n{hashtags}")

    # 👉 Save everything in JSON (automation-friendly)
    data = {
        "script": script.strip(),
        "title": title.strip(),
        "description": description.strip(),
        "hashtags": [tag.strip() for tag in hashtags.split()]
    }

    with open("content.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    print("\n✅ Saved to script.txt, meta.txt & content.json")
