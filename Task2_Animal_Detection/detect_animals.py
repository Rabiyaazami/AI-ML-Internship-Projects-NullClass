# Task2_Animal_Detection/detect_animals.py
from ultralytics import YOLO
import cv2
from tkinter import messagebox, Tk

MODEL_PATH = "runs/train/exp/weights/best.pt"  # after training
CARNIVORES = ["tiger","lion","leopard","wolf","hyena"]  # adjust per your labels

model = YOLO(MODEL_PATH)

def draw_results(img, results):
    carn_count = 0
    for r in results:
        boxes = r.boxes.data.tolist()  # xyxy, conf, cls
        for b in boxes:
            x1,y1,x2,y2,conf,cls = b[:6]
            cls = int(cls)
            name = r.names[cls]
            x1,y1,x2,y2 = map(int, (x1,y1,x2,y2))
            color = (0,0,255) if name in CARNIVORES else (0,255,0)
            if name in CARNIVORES: carn_count += 1
            cv2.rectangle(img, (x1,y1),(x2,y2), color, 2)
            cv2.putText(img, f"{name} {conf:.2f}", (x1, y1-6), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)
    return img, carn_count

def detect_on_video(path):
    cap = cv2.VideoCapture(path)
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret: break
        results = model.predict(source=frame, conf=0.25, verbose=False)
        frame, carn = draw_results(frame, results)
        cv2.imshow("Animals", frame)
        if carn > 0:
            # show popup once (simple)
            root = Tk(); root.withdraw()
            messagebox.showinfo("Carnivores detected", f"{carn} carnivorous animals detected.")
            root.destroy()
            # Avoid repeating too many popups: you can throttle this
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release(); cv2.destroyAllWindows()
