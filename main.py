from generator import ask_llama
from prompts import script_prompt, title_prompt, hashtag_prompt
from image_generator import generate_images
from voice_generator import generate_voice
from video_generator import create_video
from merge_audio import merge_audio
from add_captions import generate_srt, add_subtitles
if __name__ == "__main__":
    topic = input("Enter topic: ")

    print("\n🎬 Generating Script...\n")
    script = ask_llama(script_prompt(topic))
    print(script)

    print("\n🔥 Generating Title...\n")
    title = ask_llama(title_prompt(topic))
    print(title)

    print("\n📢 Generating Hashtags...\n")
    hashtags = ask_llama(hashtag_prompt(topic))
    print(hashtags)

    print("\n🎨 Generating Images...\n")
    images=generate_images(script)

    print("\n🎙 Generating Voice...\n")
    audio_files = generate_voice(script)

    print("\n🎬 Creating Video...\n")
    create_video(images, audio_files)

    print("\n✅ DONE! Video created: final_video.mp4")