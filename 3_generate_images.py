from image_generator import generate_images

if __name__ == "__main__":
    with open("script.txt", "r", encoding="utf-8") as f:
        script = f.read()

    print("\n🎨 Generating Images...\n")
    images = generate_images(script)

    print(f"✅ Created {len(images)} images")