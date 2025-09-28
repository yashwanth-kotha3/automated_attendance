import csv
import pickle, pandas as pd, json

# Load CSV and embeddings
df = pd.read_csv("students.csv")
with open("deepface_encodings.pickle","rb") as f:
    encodings = pickle.load(f)

master_db = {}
for _, row in df.iterrows():
    key = f"{row['ID']}_{row['Name'].replace(' ','_')}"
    if key in encodings:
        master_db[key] = {
            "ID": row["ID"],
            "Name": row["Name"],
            "RollNo": row["RollNo"],
            "Dept": row["Dept"],
            "PhotoPath": row["PhotoPath"],
            "Embedding": encodings[key]
        }

with open("master_database.json","w") as f:
    json.dump(master_db, f)

print(" master_database.json created with", len(master_db), "students")
