import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_short(topic):
    prompt = f"""
    Create a YouTube Shorts script for: {topic}

    Break into 5 scenes.
    Each scene max 6 words.
    Make it engaging and simple.
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    topic = input("Enter topic: ")
    result = generate_short(topic)

    print("\nGenerated Script:\n")
    print(result)