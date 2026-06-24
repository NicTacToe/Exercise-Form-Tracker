import cv2

from activation import detect_control_gesture
from camera import Camera
from pose_tracker import PoseTracker
from analyzers.pushup_analyzer import PushupAnalyzer
from analyzers.plank_analyzer import PlankAnalyzer
from feedback import FeedbackManager
from overlay import draw_overlay
from state import PushupState
from config import GESTURE_COOLDOWN


def main():

    camera = Camera()
    tracker = PoseTracker()

    analyzer = PushupAnalyzer()
    feedback = FeedbackManager()

    state = PushupState()

    try:
        while True:

            frame = camera.read()

            if frame is None:
                continue

            results = tracker.process(frame)

            landmarks = tracker.get_landmarks(
                results,
                frame.shape
            )

            if state.gesture_cooldown > 0:
                state.gesture_cooldown -= 1

            analysis = None
            if landmarks:

                gesture = detect_control_gesture(
                    landmarks["RIGHT_WRIST"],
                    landmarks["RIGHT_SHOULDER"],
                    landmarks["LEFT_WRIST"],
                    landmarks["LEFT_SHOULDER"]
                )

                # Handle start/stop gestures first
                if state.gesture_cooldown == 0:

                    if (
                        gesture == "START"
                        and
                        not state.tracking_active
                    ):
                        state.tracking_active = True
                        state.gesture_cooldown = GESTURE_COOLDOWN

                        feedback.reset()

                        print("Tracking Started")

                    elif (
                        gesture == "STOP"
                        and
                        state.tracking_active
                    ):
                        state.tracking_active = False
                        state.gesture_cooldown = GESTURE_COOLDOWN

                        print("Tracking Stopped")

                # Run analysis only when tracking
                if state.tracking_active:

                    analysis = analyzer.analyze(
                        landmarks,
                        state
                    )

                    feedback.update_from_analysis(
                        analysis
                    )

            frame = tracker.draw_pose(
                frame,
                results
            )

            frame = draw_overlay(
                frame,
                state,
                feedback.current,
                analysis if state.tracking_active else None
            )

            camera.show(frame)

            if camera.should_quit():
                break

    finally:
        tracker.close()
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()