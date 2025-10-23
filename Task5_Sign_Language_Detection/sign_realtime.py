import cv2
import numpy as np
import tensorflow as tf
from datetime import datetime

model = tf.keras.models.load_model('models/sign_model.h5')
class_names = ['hello', 'thanks', 'yes', 'no']

current_hour = datetime.now().hour
if not (18 <= current_hour <= 22):
    print("⏰ System active only between 6 PM and 10 PM.")
    exit()

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    roi = frame[100:400, 100:400]
    img = cv2.resize(roi, (64,64)) / 255.0
    img = np.expand_dims(img, axis=0)

    preds = model.predict(img)
    label = class_names[np.argmax(preds)]

    cv2.rectangle(frame, (100,100), (400,400), (0,255,0), 2)
    cv2.putText(frame, f"{label}", (120,90), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255,255,255), 2)

    cv2.imshow("Sign Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
