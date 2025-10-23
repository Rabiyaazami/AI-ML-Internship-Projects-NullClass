import cv2
import os

def detect_car_colour(image_path):
    # Build absolute paths
    base_dir = os.path.dirname(__file__)
    car_cascade_path = os.path.join(base_dir, 'haarcascade_car.xml')
    people_cascade_path = os.path.join(base_dir, 'haarcascade_fullbody.xml')

    # Load cascades
    car_cascade = cv2.CascadeClassifier(car_cascade_path)
    people_cascade = cv2.CascadeClassifier(people_cascade_path)

    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    cars = car_cascade.detectMultiScale(gray, 1.1, 4)
    people = people_cascade.detectMultiScale(gray, 1.1, 4)

    for (x, y, w, h) in cars:
        roi = img[y:y+h, x:x+w]
        avg_color = roi.mean(axis=(0, 1))
        blue, green, red = avg_color

        if blue > red and blue > green:  # If car is blue → red rectangle
            color = (0, 0, 255)
        else:
            color = (255, 0, 0)
        cv2.rectangle(img, (x, y), (x+w, y+h), color, 2)

    # Add people count text
    cv2.putText(img, f'People Count: {len(people)}', (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    return img
