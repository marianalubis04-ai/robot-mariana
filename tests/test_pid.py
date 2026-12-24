import unittest
from firmware.pid import PID


class TestPID(unittest.TestCase):

    def test_pid_output(self):
        pid = PID(1.0, 0.1, 0.01)
        output = pid.update(10, 5, 0.1)
        self.assertGreater(output, 0)

    def test_zero_error(self):
        pid = PID(1.0, 0.1, 0.01)
        output = pid.update(10, 10, 0.1)
        self.assertEqual(output, 0)

    def test_anti_windup(self):
        pid = PID(
            1.0, 1.0, 0.0,
            min_output=-10,
            max_output=10
        )

        for _ in range(100):
            output = pid.update(100, 0, 0.1)

        self.assertLessEqual(output, 10)
        self.assertEqual(pid.integral, 0)

    def test_invalid_dt(self):
        pid = PID(1.0, 0.1, 0.01)

        with self.assertRaises(ValueError):
            pid.update(10, 5, 0)


if __name__ == "__main__":
    unittest.main()
