import cv2
import mediapipe as mp


class HandDetector:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5,
        )
        self.mp_draw = mp.solutions.drawing_utils

    def detect(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    self.mp_hands.HAND_CONNECTIONS,
                )

        return frame, results

    def close(self):
        self.hands.close()
    def extract_landmarks(self, results):
        if not results.multi_hand_landmarks:
            return

        for hand_index, hand_landmarks in enumerate(results.multi_hand_landmarks):

            print(f"\nHand {hand_index + 1}")

            for landmark_index, landmark in enumerate(hand_landmarks.landmark):
                print(
                    f"Landmark {landmark_index} : "
                    f"{landmark.x:.4f} "
                    f"{landmark.y:.4f} "
                    f"{landmark.z:.4f}"
                )