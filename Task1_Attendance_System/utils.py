import cv2
import numpy as np
import os
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import img_to_array
from datetime import datetime
import pandas as pd

# Load emotion model
emotion_model = load_model('models/emotion_model.h5')
emotion_labels = ['Angry', 'Disgust', 'Fear', 'Happy', 'Sad', 'Surprise', 'Neutral']

# Detect face using OpenCV
def detect_faces(frame, face_cascade):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)
    return faces, gray

# Predict emotion
def predict_emotion(face_roi):
    face_roi = cv2.resize(face_roi, (48,48))
    face_roi = face_roi.astype("float") / 255.0
    face_roi = img_to_array(face_roi)
    face_roi = np.expand_dims(face_roi, axis=0)
    preds = emotion_model.predict(face_roi)
    return emotion_labels[np.argmax(preds)]

# utils.py
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def recognize_face(embedding, known_faces, threshold=0.4):
    best_match = None
    best_score = 1

    for name, known_embedding in known_faces.items():
        score = 1 - cosine_similarity([embedding], [known_embedding])[0][0]
        if score < best_score:
            best_score = score
            best_match = name

    if best_score < threshold:
        return best_match
    else:
        return "Unknown"

