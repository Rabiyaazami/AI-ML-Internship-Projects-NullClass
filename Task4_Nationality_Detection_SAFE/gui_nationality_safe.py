# # gui_nationality_safe.py
# import tkinter as tk
# from tkinter import filedialog, messagebox, Label, Button, OptionMenu, StringVar
# from PIL import Image, ImageTk
# from deepface import DeepFace
# import pandas as pd
# from datetime import datetime
# from utils_safe import detect_dress_color
# import os

# OUTPUT_DIR = "Task4_Nationality_Detection_SAFE/outputs"
# os.makedirs(OUTPUT_DIR, exist_ok=True)
# OUTPUT_FILE = f"{OUTPUT_DIR}/results.csv"

# # Initialize CSV if not present
# if not os.path.exists(OUTPUT_FILE):
#     pd.DataFrame(columns=["Time", "Nationality", "Emotion", "Age", "Dress Color"]).to_csv(OUTPUT_FILE, index=False)

# root = tk.Tk()
# root.title("Nationality & Emotion Detection (SAFE)")
# root.geometry("650x650")
# root.configure(bg="#f4f6f7")

# selected_nationality = StringVar(root)
# selected_nationality.set("Select Nationality")

# img_label = Label(root, bg="#f4f6f7")
# img_label.pack(pady=10)

# img_path = None

# def browse_file():
#     global img_path, img_display
#     img_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.jpeg *.png")])
#     if img_path:
#         img = Image.open(img_path)
#         img = img.resize((320, 320))
#         img_display = ImageTk.PhotoImage(img)
#         img_label.config(image=img_display)
#         img_label.image = img_display

# def analyze_image():
#     global img_path
#     if not img_path:
#         messagebox.showwarning("Missing File", "Please upload an image first.")
#         return
#     nationality = selected_nationality.get()
#     if nationality == "Select Nationality":
#         messagebox.showwarning("Missing Info", "Please select nationality.")
#         return

#     try:
#         # result = DeepFace.analyze(img_path=img_path, actions=["emotion", "age"], enforce_detection=False)
#         result = DeepFace.analyze(img_path=img_path, actions=["emotion", "age"],detector_backend="retinaface", enforce_detection=True)
#         print("DATA Result:", result)
#         # emotion = result[0]["dominant_emotion"]
#         # age = result[0]["age"]
#         emotion = result["dominant_emotion"]
#         age = result["age"]
#         print("Emotion:", emotion, "Age:", age)
#         dress_color = "N/A"
#         if nationality == "Indian":
#             dress_color = detect_dress_color(img_path)
#         elif nationality == "African":
#             dress_color = detect_dress_color(img_path)

#         # Prepare row
#         record = {
#             "Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
#             "Nationality": nationality,
#             "Emotion": emotion,
#             "Age": age if nationality in ["Indian", "USA"] else "N/A",
#             "Dress Color": dress_color
#         }

#         df = pd.read_csv(OUTPUT_FILE)
#         df = pd.concat([df, pd.DataFrame([record])], ignore_index=True)
#         df.to_csv(OUTPUT_FILE, index=False)

#         messagebox.showinfo(
#             "Detection Result",
#             f"Nationality: {nationality}\n"
#             f"Emotion: {emotion}\n"
#             f"Age: {record['Age']}\n"
#             f"Dress Color: {dress_color}"
#         )

#     except Exception as e:
#         messagebox.showerror("Error", f"Failed to analyze: {e}")

# # UI Elements
# Label(root, text="Nationality & Emotion Detector", font=("Arial", 16, "bold"), bg="#f4f6f7", fg="#2c3e50").pack(pady=10)
# Button(root, text="📁 Upload Image", command=browse_file, bg="#2980b9", fg="white", width=18, height=1).pack(pady=10)

# Label(root, text="Select Nationality:", bg="#f4f6f7", fg="#34495e").pack(pady=5)
# OptionMenu(root, selected_nationality, "Indian", "USA", "African", "Other").pack(pady=5)

# Button(root, text="🔍 Analyze", command=analyze_image, bg="#27ae60", fg="white", width=15, height=1).pack(pady=15)

# root.mainloop()

# NNNNNNNNNNNNNNNNNNNNNNNNN

# import tkinter as tk
# from tkinter import filedialog, messagebox
# from PIL import Image, ImageTk
# from deepface import DeepFace
# import cv2
# import numpy as np
# from sklearn.cluster import KMeans
# from collections import Counter

# # ----------------- Helper Functions -----------------

# def analyze_image(image_path, nationality):
#     """Analyze image for emotion, age, dress color"""
    
#     # 1️⃣ Emotion & Age Detection using DeepFace
#     try:
#         result = DeepFace.analyze(
#             img_path=image_path,
#             actions=['emotion', 'age'],
#             detector_backend='retinaface',
#             enforce_detection=False,
#             prog_bar=False
#         )
#         emotion = result['dominant_emotion']
#         age = result['age']
#     except Exception as e:
#         print("DeepFace error:", e)
#         emotion = "Unknown"
#         age = "Unknown"

#     # 2️⃣ Dress Color Detection
#     dress_color = detect_dress_color(image_path)
    
#     # 3️⃣ Adjust outputs based on nationality
#     output = f"Emotion: {emotion}\n"
#     if nationality.lower() == "indian":
#         output += f"Age: {age}\nDress Color: {dress_color}"
#     elif nationality.lower() == "united states":
#         output += f"Age: {age}"
#     elif nationality.lower() == "african":
#         output += f"Dress Color: {dress_color}"
#     else:
#         output += "Nationality: Other"
    
#     return output

# def detect_dress_color(image_path, k=3):
#     """Detect top 2-3 dominant colors ignoring skin/background"""
#     img = cv2.imread(image_path)
#     img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
#     # Resize for speed
#     img_small = cv2.resize(img_rgb, (100, 100))
#     pixels = img_small.reshape(-1, 3)
    
#     # Cluster colors
#     kmeans = KMeans(n_clusters=k, random_state=42)
#     kmeans.fit(pixels)
    
#     counts = Counter(kmeans.labels_)
#     dominant_colors = [kmeans.cluster_centers_[i].astype(int) for i in counts.keys()]
    
#     # Map to color names (simple nearest color approach)
#     color_names = [rgb_to_name(c) for c in dominant_colors]
    
#     return ', '.join(color_names)

# def rgb_to_name(rgb):
#     """Convert RGB to basic color name"""
#     r, g, b = rgb
#     if r > 200 and g > 200 and b > 200:
#         return "White"
#     elif r > 200 and g < 100 and b < 100:
#         return "Red"
#     elif r < 100 and g < 100 and b > 200:
#         return "Blue"
#     elif r < 100 and g > 200 and b < 100:
#         return "Green"
#     elif r > 200 and g > 200 and b < 100:
#         return "Yellow"
#     elif r < 100 and g < 100 and b < 100:
#         return "Black"
#     else:
#         return "Other"

# # ----------------- GUI -----------------

# class NationalityEmotionApp:
#     def __init__(self, root):
#         self.root = root
#         root.title("Nationality & Emotion Detection (SAFE)")
        
#         self.image_label = tk.Label(root)
#         self.image_label.pack(pady=10)
        
#         self.upload_btn = tk.Button(root, text="Upload Image", command=self.upload_image)
#         self.upload_btn.pack()
        
#         tk.Label(root, text="Select Nationality:").pack(pady=5)
#         self.nationality_var = tk.StringVar()
#         self.nationality_var.set("Indian")
#         self.dropdown = tk.OptionMenu(root, self.nationality_var, "Indian", "United States", "African", "Other")
#         self.dropdown.pack()
        
#         self.analyze_btn = tk.Button(root, text="Analyze", command=self.analyze, bg="green", fg="white")
#         self.analyze_btn.pack(pady=10)
        
#         self.image_path = None

#     def upload_image(self):
#         self.image_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.png *.jpeg")])
#         if self.image_path:
#             img = Image.open(self.image_path)
#             img = img.resize((300, 300))
#             self.tk_img = ImageTk.PhotoImage(img)
#             self.image_label.config(image=self.tk_img)

#     def analyze(self):
#         if not self.image_path:
#             messagebox.showerror("Error", "Please upload an image first")
#             return
#         nationality = self.nationality_var.get()
#         result = analyze_image(self.image_path, nationality)
#         messagebox.showinfo("Detection Result", f"Nationality: {nationality}\n{result}")

# # ----------------- Run App -----------------

# if __name__ == "__main__":
#     root = tk.Tk()
#     app = NationalityEmotionApp(root)
#     root.mainloop()




#   MMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMM

import tkinter as tk
from tkinter import filedialog, messagebox, Label, Button, OptionMenu, StringVar
from PIL import Image, ImageTk
from deepface import DeepFace
import pandas as pd
from datetime import datetime
import os
import cv2
import numpy as np

# ----------------------- CONFIG -----------------------
OUTPUT_DIR = "Task4_Nationality_Detection_SAFE/outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)
OUTPUT_FILE = f"{OUTPUT_DIR}/results.csv"

# Create output file if not exists
if not os.path.exists(OUTPUT_FILE):
    pd.DataFrame(columns=["Time", "Nationality", "Emotion", "Age", "Dress Colors"]).to_csv(OUTPUT_FILE, index=False)

# ----------------------- HELPER FUNCTION -----------------------
def detect_dress_colors(image_path, face_region):
    """
    Detects 1–3 dominant dress colors below the detected face region.
    Returns a string like 'Red & Blue' or 'White / Gray'.
    """
    img = cv2.imread(image_path)
    if img is None:
        return "Unknown"

    x, y, w, h = face_region["x"], face_region["y"], face_region["w"], face_region["h"]
    h_img, w_img, _ = img.shape

    # Define approximate torso area below face
    y1 = max(0, y + h)
    y2 = min(h_img, y1 + int(h * 2.2))
    x1 = max(0, x - int(w * 0.3))
    x2 = min(w_img, x + int(w * 1.3))

    torso = img[y1:y2, x1:x2]
    if torso.size == 0:
        return "Unknown"

    # Resize and cluster to find dominant colors
    torso_small = cv2.resize(torso, (100, 100))
    torso_rgb = cv2.cvtColor(torso_small, cv2.COLOR_BGR2RGB)
    pixels = torso_rgb.reshape((-1, 3))
    pixels = np.float32(pixels)

    # KMeans for dominant color clustering
    from sklearn.cluster import KMeans
    kmeans = KMeans(n_clusters=3, random_state=0, n_init=10)
    kmeans.fit(pixels)
    centers = np.uint8(kmeans.cluster_centers_)

    color_names = []
    for r, g, b in centers:
        if max(r, g, b) < 50:
            color_names.append("Black")
        elif min(r, g, b) > 200:
            color_names.append("White")
        elif r > g and r > b:
            color_names.append("Red")
        elif g > r and g > b:
            color_names.append("Green")
        elif b > r and b > g:
            color_names.append("Blue")
        elif abs(r - g) < 30 and b < 80:
            color_names.append("Yellow")
        elif abs(r - b) < 30 and g < 80:
            color_names.append("Magenta")
        elif abs(g - b) < 30 and r < 80:
            color_names.append("Cyan")
        else:
            color_names.append("Gray")

    # Deduplicate and combine top colors
    unique_colors = list(dict.fromkeys(color_names))
    return " & ".join(unique_colors[:2])  # Top 2 dominant colors


# ----------------------- MAIN GUI APP -----------------------
root = tk.Tk()
root.title("Nationality, Emotion & Dress Color Detector")
root.geometry("680x720")
root.configure(bg="#f4f6f7")

selected_nationality = StringVar(root)
selected_nationality.set("Select Nationality")

img_label = Label(root, bg="#f4f6f7")
img_label.pack(pady=10)
img_path = None


def browse_file():
    global img_path, img_display
    img_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.jpeg *.png")])
    if img_path:
        img = Image.open(img_path)
        img = img.resize((320, 320))
        img_display = ImageTk.PhotoImage(img)
        img_label.config(image=img_display)
        img_label.image = img_display


def analyze_image():
    global img_path
    if not img_path:
        messagebox.showwarning("Missing File", "Please upload an image first.")
        return

    nationality = selected_nationality.get()
    if nationality == "Select Nationality":
        messagebox.showwarning("Missing Info", "Please select nationality.")
        return

    try:
        result = DeepFace.analyze(
            img_path=img_path,
            actions=["emotion", "age"],
            detector_backend="retinaface",
            enforce_detection=True
        )
        print("DeepFace Result:", result)
        # Handle both dict and list result (DeepFace versions differ)
        if isinstance(result, list):
            result = result[0]
        print("DeepFace Result: 111", result)

        emotion = result["dominant_emotion"]
        age = result["age"]
        face_region = result["region"]
        dress_colors = detect_dress_colors(img_path, face_region)

        # Save result
        record = {
            "Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Nationality": nationality,
            "Emotion": emotion,
            "Age": age,
            "Dress Colors": dress_colors
        }

        df = pd.read_csv(OUTPUT_FILE)
        df = pd.concat([df, pd.DataFrame([record])], ignore_index=True)
        df.to_csv(OUTPUT_FILE, index=False)

        messagebox.showinfo(
            "Detection Result",
            f"Nationality: {nationality}\n"
            f"Emotion: {emotion}\n"
            f"Age: {age}\n"
            f"Dress Colors: {dress_colors}"
        )

    except Exception as e:
        messagebox.showerror("Error", f"Failed to analyze: {e}")


# ----------------------- UI ELEMENTS -----------------------
Label(root, text="🌍 Nationality, Emotion & Dress Detector", font=("Arial", 16, "bold"), bg="#f4f6f7", fg="#2c3e50").pack(pady=10)
Button(root, text="📁 Upload Image", command=browse_file, bg="#2980b9", fg="white", width=18, height=1).pack(pady=10)

Label(root, text="Select Nationality:", bg="#f4f6f7", fg="#34495e", font=("Arial", 11)).pack(pady=5)
OptionMenu(root, selected_nationality, "Indian", "USA", "African", "Other").pack(pady=5)

Button(root, text="🔍 Analyze Image", command=analyze_image, bg="#27ae60", fg="white", width=15, height=1).pack(pady=15)
Label(root, text="Results saved in outputs/results.csv", bg="#f4f6f7", fg="#7f8c8d").pack(pady=10)

root.mainloop()
