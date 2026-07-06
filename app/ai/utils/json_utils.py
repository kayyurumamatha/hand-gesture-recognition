import json
import os
from datetime import datetime


class JsonUtils:
    def __init__(self):
        self.capture_folder = "captures"
        os.makedirs(self.capture_folder, exist_ok=True)

    def save_landmarks(self, results):

        if not results.multi_hand_landmarks:
            print("No hand detected.")
            return

        files = [f for f in os.listdir(self.capture_folder) if f.endswith(".json")]
        filename = f"capture_{len(files)+1:03}.json"

        data = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "hands": []
        }

        for hand_number, hand in enumerate(results.multi_hand_landmarks, start=1):

            hand_data = {
                "hand_number": hand_number,
                "landmarks": []
            }

            for landmark in hand.landmark:
                hand_data["landmarks"].append({
                    "x": landmark.x,
                    "y": landmark.y,
                    "z": landmark.z
                })

            data["hands"].append(hand_data)

        with open(
            os.path.join(self.capture_folder, filename),
            "w"
        ) as file:
            json.dump(data, file, indent=4)

        print(f"{filename} saved successfully.")