## AI/ML Internship Project — Rabiya Azami

**Duration:** 28th September 2025 – 26th October 2025
**Track:** Machine Learning & Artificial Intelligence
**Title:** AI/ML Internship Tasks Submission

---

### Folder Structure

```
ML_Assignment_Rabiya/
│
├── Task1_Attendance_System/
│   ├── data/
│   ├── models/
│   ├── data_collection.py
│   ├── train_attendance.py
│   ├── recognize_attendance.py
│   └── utils.py
│
├── Task2_Face_Emotion_Detection/
│   ├── model/
│   ├── emotion_train.py
│   ├── detect_emotion.py
│
├── Task3_Object_Detection/
│   ├── object_detect.py
│   ├── utils.py
│
├── Task4_Sign_Language_Detection/
│   ├── data/
│   ├── collect_sign_data.py
│   ├── train_sign_language.py
│   ├── recognize_sign.py
│
├── Task5_Car_Colour_Detection/
│   ├── models/
│   │   └── detect_car_colour.py
│   ├── gui_car_colour.py
│   ├── haarcascade_car.xml
│   ├── haarcascade_fullbody.xml
│
├── Task6_Pose_Estimation/
│   ├── pose_estimation.py
│
├── venv/
│
├── requirements.txt
└── README.md
```

---

### Setup Instructions

1. **Create Virtual Environment**

   ```bash
   python -m venv venv
   venv\Scripts\activate   # for Windows
   ```

2. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Required Libraries**

   ```
   python-dateutil
   numpy
   pandas
   opencv-contrib-python
   matplotlib
   scikit-learn
   tensorflow
   keras
   pillow
   mediapipe
   PySimpleGUI
   openpyxl
   tqdm
   ultralytics
   scipy
   ```

---

### Tasks Overview

#### **Task 1: Attendance System**

* Detect and identify students.
* Mark them *Present/Absent* automatically.
* Detect emotions.
* Store attendance data in CSV/Excel with timestamps.
* Active time: 9:30 AM – 10:00 AM only.

**Run Commands:**

```bash
python data_collection.py     
python train_attendance.py    
python recognize_attendance.py 
```

---

#### **Task 2: Emotion Detection**

* Detects facial emotions using CNN.
* Displays live emotion detection from webcam.

**Run Command:**

```bash
python detect_emotion.py
```

---

#### **Task 3: Object Detection**

* Detects common objects in real time using YOLOv8.
* Displays bounding boxes with labels.

**Run Command:**

```bash
python object_detect.py
```

---

#### **Task 4: Sign Language Detection**

* Captures hand gestures and classifies them.
* Recognizes predefined signs like *hello*, *thank you*, etc.

**Run Commands:**

```bash
python collect_sign_data.py
python train_sign_language.py
python recognize_sign.py
```

---

#### **Task 5: Car Colour Detection**

* Detects cars and their color.
* Red box for blue cars; blue box for others.
* Counts cars and people at a signal.
* GUI-based image upload for results.


#### **Task 6: Pose Estimation**

* Detects human body landmarks.
* Estimates posture and counts people.
* Uses `mediapipe` for real-time pose detection.

---

### Output Files

* Each task generates either:

  * Processed images/videos
  * CSV/Excel reports (Task 1)
  * Live window outputs (OpenCV)

---

### Internship Report

File: `AI_ML_Internship_Report_Rabiya_Azami.docx`
Includes introduction, objectives, tasks, challenges, and outcomes.

---

### 🧾 Submission Notes

* All tasks completed independently.
* Code tested in Python 3.10 environment.
* Each task folder is self-contained.
* Report and source code submitted together.

---