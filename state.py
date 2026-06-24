class PushupState:
    def __init__(self):
        self.current_exercise = "pushup"

        self.rep_count = 0
        self.state = "UP"

        self.min_rep_angle = 180

        self.tracking_active = False
        self.gesture_cooldown = 0

        self.reset_flags()

    def reset_flags(self):
        self.rep_depth_good = True
        self.rep_back_good = True
        self.rep_head_good = True
        self.rep_hip_good = True
        self.rep_elbow_good = True

    def reset_rep_flags(self):
        self.rep_depth_good = True
        self.rep_back_good = True
        self.rep_head_good = True
        self.rep_hip_good = True
        self.rep_elbow_good = True