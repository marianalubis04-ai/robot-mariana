from pid import PID

# Membuat PID Controller
controller = PID(1.0, 0.1, 0.01)

# Target dan nilai pengukuran
setpoint = 100
measurement = 80
dt = 0.1

# Menghitung output PID
output = controller.update(setpoint, measurement, dt)

print("Setpoint:", setpoint)
print("Measurement:", measurement)
print("PID Output:", output)
