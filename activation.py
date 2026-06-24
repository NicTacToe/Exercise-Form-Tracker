def detect_control_gesture(
    right_wrist,
    right_shoulder,
    left_wrist,
    left_shoulder
):
    if (
        right_wrist["y"] < right_shoulder["y"]
        and
        left_wrist["y"] < left_shoulder["y"]
    ):
        return "STOP"

    if right_wrist["y"] < right_shoulder["y"]:
        return "START"

    return "NONE"