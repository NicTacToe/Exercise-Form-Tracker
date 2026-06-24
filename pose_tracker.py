import cv2
import mediapipe as mp


class PoseTracker:
    def __init__(
        self,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    ):
        self.mp_pose = mp.solutions.pose
        self.mp_drawing = mp.solutions.drawing_utils

        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            model_complexity=1,
            smooth_landmarks=True,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence
        )

    def process(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        results = self.pose.process(rgb)

        return results

    def draw_pose(self, frame, results):
        if not results.pose_landmarks:
            return frame

        self.mp_drawing.draw_landmarks(
            frame,
            results.pose_landmarks,
            self.mp_pose.POSE_CONNECTIONS
        )

        return frame

    def get_landmarks(self, results, frame_shape):
        if not results.pose_landmarks:
            return None

        height, width = frame_shape[:2]

        landmarks = {}

        for landmark_enum in self.mp_pose.PoseLandmark:
            landmark = results.pose_landmarks.landmark[
                landmark_enum.value
            ]

            landmarks[landmark_enum.name] = {
                "x": int(landmark.x * width),
                "y": int(landmark.y * height),
                "visibility": landmark.visibility
            }

        return landmarks

    def close(self):
        self.pose.close()