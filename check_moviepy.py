import moviepy, os
print("moviepy.__file__ =", moviepy.__file__)
print("package files:", sorted(os.listdir(os.path.dirname(moviepy.__file__))))
