from sr.robot3 import Robot

robot = Robot()

# Start moving
robot.motor_board.motors[0].power = 1
robot.motor_board.motors[1].power = 1

# Keep checking distance while moving
while True:
    distance = robot.arduino.ultrasound_measure(6, 7)  # in mm
    print(f"Right ultrasound distance: {distance / 1000:.2f} meters")

    # Stop if object is too close
    if distance < 650:  # 700 mm = 0.7 m
        robot.motor_board.motors[0].power = 0
        robot.motor_board.motors[1].power = 0
        print("Wall detected! Stopping.")
        break

    robot.sleep(0.1)  # small delay to prevent spam

