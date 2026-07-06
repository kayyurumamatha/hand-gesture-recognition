import os
import csv


class DatasetExplorer:

    def __init__(self, dataset_path):
        self.dataset_path = dataset_path

    def analyze(self):

        class_counts = {}
        total_images = 0

        for folder in os.listdir(self.dataset_path):

            folder_path = os.path.join(self.dataset_path, folder)

            if not os.path.isdir(folder_path):
                continue

            images = [
                file for file in os.listdir(folder_path)
                if file.lower().endswith(
                    (".jpg", ".jpeg", ".png")
                )
            ]

            class_counts[folder] = len(images)
            total_images += len(images)

        largest = max(class_counts, key=class_counts.get)
        smallest = min(class_counts, key=class_counts.get)

        print(f"Total Classes : {len(class_counts)}")
        print(f"Total Images  : {total_images}")
        print(f"Largest Class : {largest}")
        print(f"Smallest Class: {smallest}")

        with open("dataset_report.csv", "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(["Gesture", "Image Count"])

            for gesture, count in sorted(class_counts.items()):
                writer.writerow([gesture, count])

        print("CSV generated successfully.")