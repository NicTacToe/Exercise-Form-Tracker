from form_calc import point_line_distance

from config import (
    HEAD_THRESHOLD,
    HIP_HIGH_THRESHOLD,
    HIP_LOW_THRESHOLD,
    ELBOW_WIDTH_THRESHOLD
)

def check_back(hip, shoulder, ankle, threshold):
    return point_line_distance(
        hip,
        shoulder,
        ankle
    ) <= threshold

def check_head(nose, shoulder):
    return nose[1] <= shoulder[1] + HEAD_THRESHOLD

def check_hips(hip, shoulder):
    return not (
        hip[1] > shoulder[1] + HIP_LOW_THRESHOLD
        or
        hip[1] < shoulder[1] - HIP_HIGH_THRESHOLD
    )

def check_elbows(elbow, shoulder):
    return (
        abs(elbow[0] - shoulder[0])
        <= ELBOW_WIDTH_THRESHOLD
    )

def check_depth(min_rep_angle, threshold):
    return min_rep_angle <= threshold