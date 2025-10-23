# train_attendance.py
import os, pickle
import cv2
from deepface import DeepFace
import numpy as np

data_dir = "data"
embeddings = {}

for student in os.listdir(data_dir):
    student_path = os.path.join(data_dir, student)
    if not os.path.isdir(student_path):
        continue

    print(f"Processing {student}...")
    faces = []
    for img_file in os.listdir(student_path):
        img_path = os.path.join(student_path, img_file)
        try:
            embedding = DeepFace.represent(img_path=img_path, model_name='Facenet')[0]['embedding']
            faces.append(embedding)
        except:
            pass

    if faces:
        embeddings[student] = np.mean(faces, axis=0)

os.makedirs("models", exist_ok=True)
with open("models/face_recognizer.pkl", "wb") as f:
    pickle.dump(embeddings, f)

print("✅ Face model trained and saved to models/face_recognizer.pkl")

