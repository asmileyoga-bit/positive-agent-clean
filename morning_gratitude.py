from moviepy.editor import ColorClip, TextClip, CompositeVideoClip, AudioFileClip
import os

# ==========================
#  CONFIGURATION
# ==========================
OUTPUT_FILE = "morning_gratitude.mp4"
DURATION = 5        # seconds
FPS = 24
VIDEO_SIZE = (1280, 720)
BACKGROUND_COLOR = (255, 223, 186)   # warm sunrise tone (light orange)
TEXT_COLOR = "black"
FONT_SIZE = 60
FONT = "Arial-Bold"  # or "Arial" if bold not available

# Optional: background music (place a short mp3 next to this script)
MUSIC_FILE = "morning_music.mp3"  # optional, can skip if not present

# ==========================
#  VIDEO CREATION
# ==========================

print("🎥 Generating Morning Gratitude video...")

# 1. Background color clip
bg_clip = ColorClip(size=VIDEO_SIZE, color=BACKGROUND_COLOR, duration=DURATION)

# 2. Text overlay
text = "Start your day with Gratitude 🌞"
txt_clip = (
    TextClip(text, fontsize=FONT_SIZE, color=TEXT_COLOR, font=FONT)
    .set_duration(DURATION)
    .set_position("center")
)

# 3. Combine
final_clip = CompositeVideoClip([bg_clip, txt_clip])

# 4. Optional: add background music if exists
if os.path.exists(MUSIC_FILE):
    audio = AudioFileClip(MUSIC_FILE).subclip(0, DURATION)
    final_clip = final_clip.set_audio(audio)
    print(f"🎵 Added background music: {MUSIC_FILE}")
else:
    print("⚠️ No background music found (skipping audio).")

# 5. Export
final_clip.write_videofile(OUTPUT_FILE, fps=FPS, threads=4)
print(f"✅ Done! Video saved as {OUTPUT_FILE}")
