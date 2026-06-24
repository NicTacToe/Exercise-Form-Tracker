from form_calc import calculate_angle

from form_check import (
    check_back,
    check_head,
    check_hips,
    check_elbows,
    check_depth
)

from config import (
    UP_THRESHOLD,
    DOWN_THRESHOLD,
    MIN_DEPTH_GOOD,
    BACK_DEVIATION_THRESHOLD
)


class PushupAnalyzer:

    def analyze(self, landmarks, state):
        completed_rep = False
        rep_is_good = False

        shoulder = (
            landmarks["RIGHT_SHOULDER"]["x"],
            landmarks["RIGHT_SHOULDER"]["y"]
        )

        elbow = (
            landmarks["RIGHT_ELBOW"]["x"],
            landmarks["RIGHT_ELBOW"]["y"]
        )

        wrist = (
            landmarks["RIGHT_WRIST"]["x"],
            landmarks["RIGHT_WRIST"]["y"]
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

        elbow_angle = calculate_angle(
            shoulder,
            elbow,
            wrist
        )

        state.min_rep_angle = min(
            state.min_rep_angle,
            elbow_angle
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

        hip_good = check_hips(
            hip,
            shoulder
        )

        elbow_good = check_elbows(
            elbow,
            shoulder
        )

        if not back_good:
            state.rep_back_good = False

        if not head_good:
            state.rep_head_good = False

        if not hip_good:
            state.rep_hip_good = False

        if not elbow_good:
            state.rep_elbow_good = False

        # Pushup state machine
        if (
            state.state == "UP"
            and
            elbow_angle < DOWN_THRESHOLD
        ):
            state.state = "DOWN"

        elif (
            state.state == "DOWN"
            and
            elbow_angle > UP_THRESHOLD
        ):

            state.rep_depth_good = check_depth(
                state.min_rep_angle,
                MIN_DEPTH_GOOD
            )

            rep_is_good = (
                state.rep_depth_good
                and state.rep_back_good
                and state.rep_head_good
                and state.rep_hip_good
                and state.rep_elbow_good
            )

            if rep_is_good:
                state.rep_count += 1

            state.state = "UP"

            state.min_rep_angle = 180

            completed_rep = True

            state.reset_rep_flags()

        return {
            "angle": elbow_angle,
            "back_good": back_good,
            "head_good": head_good,
            "hip_good": hip_good,
            "elbow_good": elbow_good,
            "completed_rep": completed_rep,
            "rep_is_good": rep_is_good
        }