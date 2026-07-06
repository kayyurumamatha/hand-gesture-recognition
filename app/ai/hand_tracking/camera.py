import cv2
class Camera:
    def __init__(self, index=0):
        self.index = index
        self.cap = None
    def open(self):
        self.cap = cv2.VideoCapture(self.index, cv2.CAP_DSHOW)

        if not self.cap.isOpened():
            print("Error: Cannot access webcam")
            return False

        return True
    def read(self):
        if self.cap is None or not self.cap.isOpened():
            return False, None
        return self.cap.read()
    def release(self):
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()