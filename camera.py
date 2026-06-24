import cv2


class Camera:
    def __init__(self, camera_index=0):
        self.capture = cv2.VideoCapture(camera_index)

        if not self.capture.isOpened():
            raise RuntimeError("Could not open camera")

    def read(self):
        success, frame = self.capture.read()

        if not success:
            return None

        # Mirror image for natural view
        frame = cv2.flip(frame, 1)

        return frame

    def release(self):
        if self.capture:
            self.capture.release()

    @staticmethod
    def show(frame, window_name="Pushup Tracker"):
        cv2.imshow(window_name, frame)

    @staticmethod
    def get_key():
        return cv2.waitKey(1) & 0xFF

    @staticmethod
    def should_quit(key):
        return key == ord("q")
