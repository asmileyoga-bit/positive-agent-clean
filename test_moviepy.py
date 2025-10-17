# test_moviepy.py
from moviepy.editor import ColorClip
clip = ColorClip(size=(320,240), color=(255,0,0)).set_duration(1)  # 1-second red clip
clip.write_videofile("test_output.mp4", fps=24, verbose=True)
print(">>> DONE - check test_output.mp4 in current folder.")

