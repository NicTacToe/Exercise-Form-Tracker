from collections import deque

from config import FEEDBACK_HISTORY_LEN


class FeedbackManager:

    def __init__(self):

        self.history = deque(
            maxlen=FEEDBACK_HISTORY_LEN
        )

        self.current = (
            "Raise left hand to start"
        )

    def add(self, message):
        self.history.append(message)

    def update(self):

        if len(self.history) == 0:
            return

        most_common = max(
            set(self.history),
            key=self.history.count
        )

        if self.history.count(
            most_common
        ) >= 3:
            self.current = most_common

    def update_from_analysis(
        self,
        analysis
    ):

        if not analysis["back_good"]:
            self.add(
                "Straighten your back"
            )

        elif (
            "hip_good" in analysis
            and
            not analysis["hip_good"]
        ):
            self.add(
                "Raise your hips"
            )

        elif not analysis["head_good"]:
            self.add(
                "Keep head neutral"
            )

        elif (
            "elbow_good" in analysis
            and
            not analysis["elbow_good"]
        ):
            self.add(
                "Keep elbows tucked"
            )

        else:
            self.add(
                "Good form"
            )

        self.update()

    def reset(self, message="Tracking Started"):

        self.history.clear()

        self.current = message
