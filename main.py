import os
import cv2
from PIL import Image

folder = r"C:\Users\avane\Documents\Image\images"
exts = ('.jpg', '.jpeg', '.png', '.webp')

fps = 1
# collect images and sort
files = sorted([f for f in os.listdir(folder) if f.lower().endswith(exts)])
if not files:
    raise SystemExit("No images found")

#compute mean size over image files
total_w = total_h = 0
for f in files:
    with Image.open(os.path.join(folder,f)) as im:
        w, h = im.size
        total_w+= w; total_h += h
mean_w = total_w // len(files)
mean_h = total_h // len(files)

# resize and save to temporary folder or overwrite (convert to RGB first)
resized_folder = os.path.join(folder, "resized")
os.makedirs(resized_folder, exist_ok=True)
resized_files = []

for f in files:
    with Image.open(os.path.join(folder, f)) as im:
        im = im.convert('RGB')
        im_resized = im.resize((mean_w, mean_h), Image.Resampling.LANCZOS)
        outname = os.path.splitext(f)[0] + '.jpg'
        outpath = os.path.join(resized_folder, outname)

        im_resized.save(outpath, 'JPEG', quality=95)
        resized_files.append(outname)

# create video
out_video = os.path.join(folder, "MyFirstVideo.mp4")
first_frame = cv2.imread(os.path.join(resized_folder, resized_files[0]))
h, w = first_frame.shape[:2]
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
video = cv2.VideoWriter(out_video, fourcc, fps, (w, h))

for f in files:
    frame = cv2.imread(os.path.join(resized_folder, f))
    if frame is None:
        continue
    video.write(frame)

video.release()