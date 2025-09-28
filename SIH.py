# preprocess_images.py
import os
from PIL import Image, ExifTags

SRC = r"C:\Users\manas\OneDrive\Desktop\attendance_dataset_techtitans"   # change to your folder name
DST = "dataset"                       # output folder

os.makedirs(DST, exist_ok=True)

def fix_orientation(img):
    try:
        for orientation in ExifTags.TAGS.keys():
            if ExifTags.TAGS[orientation]=='Orientation':
                break
        exif = img._getexif()
        if exif is None:
            return img
        orient = exif.get(orientation, None)
        if orient == 3:
            img = img.rotate(180, expand=True)
        elif orient == 6:
            img = img.rotate(270, expand=True)
        elif orient == 8:
            img = img.rotate(90, expand=True)
    except Exception:
        pass
    return img

count = 0
for root, dirs, files in os.walk(SRC):
    for f in files:
        if f.lower().endswith((".jpg",".jpeg",".png")):
            srcp = os.path.join(root, f)
            # parse name like 01_First_Last_1.jpg
            try:
                id_name = f.split("_", 3)   # ["01","First","Last","1.jpg"]
            except:
                id_name = None
            img = Image.open(srcp)
            img = fix_orientation(img)
            img = img.convert("RGB")
            img = img.resize((512,512))   # standard size
            # create destination path preserving person folder name
            person_folder = os.path.basename(root)
            out_dir = os.path.join(DST, person_folder)
            os.makedirs(out_dir, exist_ok=True)
            outp = os.path.join(out_dir, os.path.splitext(f)[0] + ".jpg")
            img.save(outp, quality=85)
            count += 1

print(f"Processed {count} images into {DST}/")
