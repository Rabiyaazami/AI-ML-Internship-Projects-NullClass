from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk
import cv2
from models.detect_car_colour import detect_car_colour

def upload_image():
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg;*.png")])
    if not file_path:
        return

    result_img = detect_car_colour(file_path)
    result_rgb = cv2.cvtColor(result_img, cv2.COLOR_BGR2RGB)
    img_pil = Image.fromarray(result_rgb)
    img_tk = ImageTk.PhotoImage(img_pil)

    lbl_img.config(image=img_tk)
    lbl_img.image = img_tk

root = Tk()
root.title("🚗 Car Colour & People Detection")
root.geometry("900x700")
root.configure(bg="#f5f5f5")

Label(root, text="Car Colour & People Detector", font=("Arial", 18, "bold"), bg="#f5f5f5").pack(pady=10)

Button(root, text="Upload Image", command=upload_image, bg="#4CAF50", fg="white",
       font=("Arial", 14, "bold"), padx=20, pady=5).pack(pady=10)

lbl_img = Label(root, bg="#ddd")
lbl_img.pack(padx=20, pady=20, expand=True)

root.mainloop()
