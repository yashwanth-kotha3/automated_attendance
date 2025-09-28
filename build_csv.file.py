# build_csv.py
import os
import pandas as pd

DATASET_DIR = "dataset"   # created by preprocess_images.py
rows = []
# If you used subfolders like "01_First_Last", parse them
for person_folder in sorted(os.listdir(DATASET_DIR)):
    pf = os.path.join(DATASET_DIR, person_folder)
    if not os.path.isdir(pf):
        continue
    # try parse ID and Name from folder name "01_First_Last"
    parts = person_folder.split("_", 2)
    if len(parts) >= 3:
        ID = parts[0]
        Name = parts[1] + " " + parts[2]
    else:
        ID = person_folder
        Name = person_folder.replace("_"," ")
    # choose the first image as reference photo path (or list)
    images = [os.path.join(pf, x) for x in sorted(os.listdir(pf)) if x.lower().endswith(".jpg")]
    for img in images:
        rows.append({
            "ID": ID,
            "Name": Name,
            "RollNo": ID,        # temporary - you can replace with real roll numbers
            "Dept": "",          # fill later or leave blank
            "PhotoPath": img
        })

df = pd.DataFrame(rows, columns=["ID","Name","RollNo","Dept","PhotoPath"])
df.to_csv("students.csv", index=False)
print("students.csv created with", len(df), "rows")
