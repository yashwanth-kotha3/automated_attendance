import firebase_admin
from firebase_admin import credentials, firestore
import json
import os

# --- This block builds reliable paths to your files ---
# Get the absolute path of the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Create full paths for your JSON files
db_path = os.path.join(script_dir, "master_database.json")
key_path = os.path.join(script_dir, "serviceAccountKey.json")
# ---

# 1. Load your master_database.json using the full path
with open(db_path, "r") as f: # <-- CHANGED
    data = json.load(f)

# 2. Connect to Firebase using the full path
cred = credentials.Certificate(key_path) # <-- CHANGED
firebase_admin.initialize_app(cred)
db = firestore.client()

# 3. Upload each student record
# Case 1: If JSON is like {"S001": {...}, "S002": {...}}
if isinstance(data, dict):
    for student_id, student_data in data.items():
        print(f"Uploading {student_id}...")
        db.collection("students").document(student_id).set(student_data)

# Case 2: If JSON is like [{"ID": "S001", "Name": "..."}]
elif isinstance(data, list):
    for student in data:
        # Ensure the student ID is a string and exists before uploading
        if "ID" in student:
            student_id = str(student.get("ID"))
            print(f"Uploading {student_id}...")
            db.collection("students").document(student_id).set(student)
        else:
            print("Skipping a record because it has no 'ID' field.")

# This now runs after the loops are finished
print("\n✅ Master database successfully uploaded to Firebase!") # <-- CHANGED & IMPROVED