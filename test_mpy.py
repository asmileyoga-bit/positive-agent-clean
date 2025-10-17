from moviepy.editor import ColorClip

clip = ColorClip(size=(320,240), color=(0,255,0)).set_duration(2)
clip.write_videofile("test_ok.mp4", fps=24, verbose=True)