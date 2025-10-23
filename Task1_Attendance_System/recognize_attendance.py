# recognize_attendance.py
import cv2, pickle, pandas as pd
from deepface import DeepFace
from datetime import datetime
import os
from utils import recognize_face

# time-based access
current_time = datetime.now().time()
if not (datetime.strptime("09:30", "%H:%M").time() <= current_time <= datetime.strptime("10:00", "%H:%M").time()):
    print("⏰ Attendance window closed. Run only between 9:30AM–10:00AM.")
    exit()

with open("models/face_recognizer.pkl", "rb") as f:
    known_faces = pickle.load(f)

attendance = []

cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret:
        break

    try:
        result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
        embedding = DeepFace.represent(img_path=frame, model_name='Facenet', enforce_detection=False)[0]['embedding']

        name = recognize_face(embedding, known_faces)
        emotion = result[0]['dominant_emotion']
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if name != "Unknown":
            attendance.append({
                'Name': name,
                'Emotion': emotion,
                'Time': timestamp,
                'Status': 'Present'
            })

            cv2.putText(frame, f"{name} - {emotion}", (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.imshow("Attendance System", frame)

    except Exception as e:
        pass

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

df = pd.DataFrame(attendance)
os.makedirs("output", exist_ok=True)
df.to_csv("output/attendance_log.csv", index=False)
print("✅ Attendance marked successfully and saved in output/attendance_log.csv")

