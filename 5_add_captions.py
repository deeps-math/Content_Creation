from merge_audio import merge_audio
from add_captions import generate_srt, add_subtitles

if __name__ == "__main__":

    print("\n🎧 Merging Audio...")
    merge_audio()

    print("\n🧠 Generating Subtitles...")
    generate_srt("full_audio.mp3", "subs.srt")

    print("\n🎬 Adding Captions...")
    add_subtitles("final_video.mp4", "subs.srt", "final_with_captions.mp4")

    print("\n🔥 DONE: final_with_captions.mp4")