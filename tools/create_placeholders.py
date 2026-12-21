#!/usr/bin/env python3
"""Create placeholder WebP frames for testing the scroll site."""
from PIL import Image, ImageDraw, ImageFont
import os

frames_dir = r"C:\Users\tarun\website\rainwater-scroll\frames"
os.makedirs(frames_dir, exist_ok=True)

# 9 chapters, ~450 frames total at 12fps over ~37 seconds
# ~50 frames per chapter
WIDTH, HEIGHT = 1400, 1050  # 4:3 aspect
CHAPTERS = [
    ("Rain", "#1a3a4a", "#00d4aa"),
    ("Rooftop", "#1a3a4a", "#00d4aa"),
    ("Collection", "#1a4a3a", "#00d4aa"),
    ("First Flush", "#2a4a3a", "#00d4aa"),
    ("Filtration", "#1a4a4a", "#00d4aa"),
    ("Storage", "#0a3a4a", "#00d4aa"),
    ("Calculation", "#0a2a4a", "#00d4aa"),
    ("Water Saved", "#0a3a3a", "#00d4aa"),
    ("Awareness", "#0a4a4a", "#00d4aa"),
]

frame_idx = 1
for ch_name, bg_color, accent in CHAPTERS:
    frames_per_chapter = 50
    for i in range(frames_per_chapter):
        img = Image.new('RGB', (WIDTH, HEIGHT), bg_color)
        draw = ImageDraw.Draw(img)

        # Draw chapter name
        try:
            font = ImageFont.truetype("arial.ttf", 60)
            font_small = ImageFont.truetype("arial.ttf", 30)
        except:
            font = ImageFont.load_default()
            font_small = ImageFont.load_default()

        # Chapter label
        text = f"Chapter {frame_idx//50 + 1}: {ch_name}"
        bbox = draw.textbbox((0, 0), text, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text(((WIDTH - tw) // 2, HEIGHT // 2 - 100), text, fill=accent, font=font)

        # Frame counter
        counter = f"Frame {frame_idx:04d}"
        bbox = draw.textbbox((0, 0), counter, font=font_small)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text(((WIDTH - tw) // 2, HEIGHT // 2 + 50), counter, fill="#66ffff", font=font_small)

        # Progress bar
        bar_w = int((i / frames_per_chapter) * 800)
        draw.rectangle([300, HEIGHT // 2 + 120, 300 + bar_w, HEIGHT // 2 + 140], fill=accent)
        draw.rectangle([300, HEIGHT // 2 + 120, 1100, HEIGHT // 2 + 140], outline=accent, width=2)

        # Save as WebP
        out_path = os.path.join(frames_dir, f"frame_{frame_idx:04d}.webp")
        img.save(out_path, "WEBP", quality=82)
        frame_idx += 1

# Create manifest
import json
manifest = {"count": frame_idx - 1, "pattern": "frames/frame_%04d.webp"}
with open(os.path.join(frames_dir, "frames.json"), "w") as f:
    json.dump(manifest, f)

print(f"Created {frame_idx - 1} placeholder frames")
print(f"Manifest: {manifest}")