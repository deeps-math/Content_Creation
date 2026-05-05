from voice_generator import generate_voice

if __name__ == "__main__":
    with open("script.txt", "r", encoding="utf-8") as f:
        script = f.read()

    print("\n🎙 Generating Audio...\n")
    audio_files = generate_voice(script)

    print(f"✅ Created {len(audio_files)} audio files")