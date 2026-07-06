import cv2
import time

from app.ai.hand_tracking.camera import Camera
from app.ai.hand_tracking.detector import HandDetector
from app.ai.utils.json_utils import JsonUtils
from dataset_analysis.explorer import DatasetExplorer

explorerr = DatasetExplorer(r"C:\Users\kayyu\Downloads\archive (17)\asl_alphabet_train\asl_alphabet_train")

explorerr.analyze()
camera = Camera()
detector = HandDetector()
json_utils = JsonUtils()

if not camera.open():
    exit()

prev_time = 0

while True:
    ret, frame = camera.read()

    if not ret:
        break

    # Detect hands
    frame, results = detector.detect(frame)

    # Extract and print landmarks
    detector.extract_landmarks(results)

    # ---------------- FPS ----------------
    current_time = time.time()
    fps = 1 / (current_time - prev_time) if prev_time != 0 else 0
    prev_time = current_time

    cv2.putText(
        frame,
        f"FPS: {int(fps)}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # ------------ Hand Count ------------
    if results.multi_hand_landmarks:
        hand_count = len(results.multi_hand_landmarks)

        cv2.putText(
            frame,
            f"Hands Detected: {hand_count}",
            (10, 65),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 0, 0),
            2
        )
    else:
        cv2.putText(
            frame,
            "No Hand Detected",
            (10, 65),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )

    # Display webcam
    cv2.imshow("Hand Tracking", frame)

    # Keyboard input
    key = cv2.waitKey(1) & 0xFF

    # Save landmarks as JSON
    if key == ord('s'):
        json_utils.save_landmarks(results)

    # Quit application
    if key == ord('q'):
        break

    # Close if window is closed
    if cv2.getWindowProperty("Hand Tracking", cv2.WND_PROP_VISIBLE) < 1:
        break

camera.release()
detector.close()
cv2.destroyAllWindows()