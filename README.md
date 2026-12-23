# Robot Mariana

Repository pengembangan sistem robot menggunakan
Version Control System (Git).

## Project

Implementasi sederhana PID Controller menggunakan Python.

## Structure

- hardware: dokumentasi perangkat keras
- firmware: program pengendali
- ros2_ws: workspace ROS 2
- docker: konfigurasi lingkungan
- docs: dokumentasi proyek
- .github/workflows: konfigurasi CI/CD

## PID Controller

The PID controller uses three parameters:

- Kp: Proportional gain
- Ki: Integral gain
- Kd: Derivative gain

The controller calculates an output based on
the difference between setpoint and measurement.
