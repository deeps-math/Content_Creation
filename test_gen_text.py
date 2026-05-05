import json
from generator import ask_llama
from prompts import script_prompt, title_prompt, hashtag_prompt, description_prompt

if __name__ == "__main__":
    topic = input("Enter topic: ")

    print("\n🎬 Generating Script...\n")
    script = ask_llama(script_prompt(topic))
print(script)
   