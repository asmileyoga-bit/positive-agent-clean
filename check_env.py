import sys, os

print("PYTHON executable:", sys.executable)
print("sys.path first entries:", sys.path[:4])

# check moviepy
try:
    import moviepy
    pkg = os.path.dirname(moviepy.__file__)
    print("MoviePy installed from:", pkg)
    items = sorted(os.listdir(pkg))
    print("MoviePy top files:", items)
    print("has editor.py:", 'editor.py' in items)
    print("has editor package/folder:", 'editor' in items)
except Exception as e:
    print("MoviePy import ERROR:", type(e).__name__, e)

# check ffmpeg and imagemagick on PATH
import shutil
print("ffmpeg on PATH:", shutil.which("ffmpeg"))
print("magick (ImageMagick) on PATH:", shutil.which("magick"))
print("magick exe full path (powershell env var may differ):", os.environ.get("IMAGEMAGICK_BINARY"))
