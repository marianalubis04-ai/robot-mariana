class PID:
    def __init__(self, kp, ki, kd,
                 min_output=-100, max_output=100):

        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.min_output = min_output
        self.max_output = max_output

        self.integral = 0.0
        self.previous_error = 0.0

    def update(self, setpoint, measurement, dt):

        if dt <= 0:
            raise ValueError("dt must be positive")

        error = setpoint - measurement

        derivative = (
            error - self.previous_error
        ) / dt

        candidate_integral = (
            self.integral + error * dt
        )

        raw_output = (
            self.kp * error
            + self.ki * candidate_integral
            + self.kd * derivative
        )

        # Anti-windup protection
        if (
            self.min_output <= raw_output <= self.max_output
            or (raw_output > self.max_output and error < 0)
            or (raw_output < self.min_output and error > 0)
        ):
            self.integral = candidate_integral

        output = (
            self.kp * error
            + self.ki * self.integral
            + self.kd * derivative
        )

        output = max(
            self.min_output,
            min(self.max_output, output)
        )

        self.previous_error = error

        return output
