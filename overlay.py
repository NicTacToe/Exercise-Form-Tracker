import cv2


def draw_overlay(
    frame,
    state,
    feedback_message,
    analysis=None,
    tracking_instruction="RAISE LEFT HAND TO START"
):
    status_text = (
        "TRACKING ACTIVE"
        if state.tracking_active
        else
        tracking_instruction
    )

    status_color = (
        (0, 255, 0)
        if state.tracking_active
        else
        (0, 0, 255)
    )

    cv2.putText(
        frame,
        status_text,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        status_color,
        2
    )

    if not state.tracking_active:
        return frame

    cv2.putText(
        frame,
        f"Exercise: {state.current_exercise.upper()}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )

    if state.current_exercise == "pushup":

        cv2.putText(
            frame,
            f"Reps: {state.rep_count}",
            (20, 115),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

        if analysis is not None:

            cv2.putText(
                frame,
                f"Angle: {int(analysis['angle'])}",
                (20, 150),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2
            )

            cv2.putText(
                frame,
                f"Back: {'GOOD' if analysis['back_good'] else 'BAD'}",
                (20, 185),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0) if analysis["back_good"] else (0, 0, 255),
                2
            )

            cv2.putText(
                frame,
                f"Head: {'GOOD' if analysis['head_good'] else 'BAD'}",
                (20, 220),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0) if analysis["head_good"] else (0, 0, 255),
                2
            )

            cv2.putText(
                frame,
                f"Hips: {'GOOD' if analysis['hip_good'] else 'BAD'}",
                (20, 255),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0) if analysis["hip_good"] else (0, 0, 255),
                2
            )

            cv2.putText(
                frame,
                f"Elbows: {'GOOD' if analysis['elbow_good'] else 'BAD'}",
                (20, 290),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0) if analysis["elbow_good"] else (0, 0, 255),
                2
            )

    elif state.current_exercise == "plank":

        duration = (
            analysis["duration"]
            if analysis is not None
            else state.plank_duration
        )

        cv2.putText(
            frame,
            f"Duration: {duration:.1f}s",
            (20, 115),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

        if analysis is not None:

            cv2.putText(
                frame,
                f"Back: {'GOOD' if analysis['back_good'] else 'BAD'}",
                (20, 150),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0) if analysis["back_good"] else (0, 0, 255),
                2
            )

            cv2.putText(
                frame,
                f"Head: {'GOOD' if analysis['head_good'] else 'BAD'}",
                (20, 185),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0) if analysis["head_good"] else (0, 0, 255),
                2
            )

    cv2.putText(
        frame,
        f"Feedback: {feedback_message}",
        (20, 335),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    return frame
