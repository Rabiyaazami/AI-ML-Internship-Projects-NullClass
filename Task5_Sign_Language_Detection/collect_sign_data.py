import cv2
import os

# List of sign classes
classes = ['hello', 'thanks', 'yes', 'no']
num_samples = 100  # images per class

dataset_path = 'dataset'
os.makedirs(dataset_path, exist_ok=True)

cap = cv2.VideoCapture(0)

for class_name in classes:
    print(f"\nCollecting data for class '{class_name}'")
    class_dir = os.path.join(dataset_path, class_name)
    os.makedirs(class_dir, exist_ok=True)

    print("Press 's' to start capturing and 'q' to stop early.")
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Frame", frame)
        key = cv2.waitKey(1)

        if key == ord('s'):
            print("Started capturing...")
            count = 0
            while count < num_samples:
                ret, frame = cap.read()
                if not ret:
                    break
                frame = cv2.flip(frame, 1)
                roi = frame[100:400, 100:400]  # region of interest
                save_path = os.path.join(class_dir, f"{count}.jpg")
                cv2.imwrite(save_path, roi)
                count += 1

                cv2.rectangle(frame, (100, 100), (400, 400), (0, 255, 0), 2)
                cv2.putText(frame, f"{class_name} - {count}/{num_samples}",
                            (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
                cv2.imshow("Frame", frame)

                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break

            print(f"Finished capturing {count} images for '{class_name}'")
            break

        elif key == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()
