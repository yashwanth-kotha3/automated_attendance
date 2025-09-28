from deepface import DeepFace
import pandas as pd
import os
import pickle
import numpy as np

# Load CSV
df = pd.read_csv("students.csv")
embeddings = {}  # map ID_Name -> list of embeddings

for idx, row in df.iterrows():
    path = row["PhotoPath"]
    key = f"{row['ID']}_{row['Name'].replace(' ','_')}"
    try:
        # Compute embedding using DeepFace (default 'Facenet' model)
        emb = DeepFace.represent(img_path=path, model_name='Facenet', enforce_detection=False)
        # DeepFace.represent returns a list of dicts, extract vector
        vec = emb[0]["embedding"]
        embeddings.setdefault(key, []).append(vec)
    except Exception as e:
        # Print warning but continue
        print(f"Warning: Could not process {path}. Error: {e}")

# Average embeddings per person
avg_embeddings = {}
for k, arr in embeddings.items():
    avg_embeddings[k] = list(np.mean(arr, axis=0))

# Save to pickle
with open("deepface_encodings.pickle", "wb") as f:
    pickle.dump(avg_embeddings, f)

print("Saved embeddings for", len(avg_embeddings), "people to deepface_encodings.pickle")
