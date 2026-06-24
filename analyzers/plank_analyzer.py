import time

from form_check import (
    check_back,
    check_head
)

from config import (
    BACK_DEVIATION_THRESHOLD
)


class PlankAnalyzer:

    def analyze(self, landmarks, state):

        shoulder = (
            landmarks["RIGHT_SHOULDER"]["x"],
            landmarks["RIGHT_SHOULDER"]["y"]
        )

        hip = (
            landmarks["RIGHT_HIP"]["x"],
            landmarks["RIGHT_HIP"]["y"]
        )

        ankle = (
            landmarks["RIGHT_ANKLE"]["x"],
            landmarks["RIGHT_ANKLE"]["y"]
        )

        nose = (
            landmarks["NOSE"]["x"],
            landmarks["NOSE"]["y"]
        )

        back_good = check_back(
            hip,
            shoulder,
            ankle,
            BACK_DEVIATION_THRESHOLD
        )

        head_good = check_head(
            nose,
            shoulder
        )

        plank_good = (
            back_good
            and
            head_good
        )

        if plank_good:

            if not state.plank_active:
                state.plank_active = True
                state.plank_start_time = time.time()

            state.plank_duration = (
                time.time()
                - state.plank_start_time
            )

        else:

            state.plank_active = False
            state.plank_start_time = None

        return {
            "exercise": "plank",
            "back_good": back_good,
            "head_good": head_good,
            "plank_active": state.plank_active,
            "duration": state.plank_duration
        }