import os
os.environ["IMAGEIO_FFMPEG_EXE"] = "C:/ffmpeg-8.1-essentials_build/bin/ffmpeg.exe"

from moviepy.editor import ImageClip
from PIL import Image
import numpy as np

# 👉 USE EXACT IMAGE PATH (copy from your folder)
img_path = "C:/Users/deepa/imageai/ComfyUI/output/SD1.5_00001_.png"

print("Loading image:", img_path)

# Load via PIL
pil_img = Image.open(img_path).convert("RGB")
np_img = np.array(pil_img)

print("Image shape:", np_img.shape)

# Create video
clip = ImageClip(np_img).set_duration(5)

clip.write_videofile("debug_video.mp4", fps=24)