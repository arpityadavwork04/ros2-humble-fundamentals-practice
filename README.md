# ROS2 Humble Fundamentals & Hardware Interface Practice

## 1. Project Overview
A consolidated collection of foundational ROS2 Humble packages covering Object-Oriented (`rclpy.node.Node`) programming, Publishers/Subscribers, Service Clients, Turtlesim closed-loop control, basic URDF visualization, and actuator servo control.

## 2. Objectives
- Master ROS2 Python OOP node architecture, timers, logging, and parameter handling.
- Implement closed-loop proportional controllers and service calls in `turtlesim`.
- Build and visualize a starter URDF robot model in RViz2 (`my_prac`).
- Develop a standalone actuator control node (`servo_pkg`) for hardware servo integration.

## 3. Technologies Used
- **Middleware:** ROS2 Humble (Ubuntu 22.04)
- **Language:** Python 3 (`rclpy`)
- **Tools & Simulators:** `turtlesim`, RViz2, `robot_state_publisher`, `joint_state_publisher_gui`

## 4. System Architecture
Consolidates three standalone ROS2 packages (`my_robot_controller`, `my_prac`, `servo_pkg`) demonstrating topic pub/sub, service clients, URDF TF visualization, and servo actuator control.

## 5. Hardware / Simulation Components
- **Turtlesim Simulator:** Used for testing velocity publishing, pose feedback, and service requests.
- **Starter URDF (`my_prac/urdf/robo.urdf`):** Basic link-joint robot description for RViz2 TF visualization.
- **Servo Actuator (`servo_pkg`):** Software interface node for position-controlled robotic servos.

## 6. ROS2 Packages
- `my_robot_controller`: Executables `spin`, `life`, `turtle_controller`, and OOP pub/sub & service scripts.
- `my_prac`: Executables `node1`, `pub1`, `sub1`, `mover1`, and `display.launch.py`.
- `servo_pkg`: Executable `servo_controller` for servo motor control.

## 7. Node Communication
- `turtle_controller` subscribes to `/turtle1/pose`, computes steering/velocity commands based on boundary limits, publishes to `/turtle1/cmd_vel`, and calls `/turtle1/set_pen` asynchronously.
- `display.launch.py` launches `robot_state_publisher`, `joint_state_publisher_gui`, and `rviz2` to inspect `robo.urdf`.

## 8. Topics, Services and Actions
- `/turtle1/cmd_vel` (`geometry_msgs/msg/Twist`): Velocity commands (`my_robot_controller`).
- `/turtle1/pose` (`turtlesim/msg/Pose`): Pose feedback (`my_robot_controller`).
- `/turtle1/set_pen` (`turtlesim/srv/SetPen`): Pen color/width service (`my_robot_controller`).
- `/joint_states` (`sensor_msgs/msg/JointState`): Joint state updates (`my_prac`).

## 9. TF Frame Structure
`my_prac/urdf/robo.urdf` publishes robot link transforms via `robot_state_publisher` for visualization in RViz2.

## 10. Sensor Integration
- Uses simulated pose feedback (`/turtle1/pose`) in `my_robot_controller` for closed-loop boundary avoidance.

## 11. Installation
`sudo apt update && sudo apt install -y ros-humble-turtlesim ros-humble-robot-state-publisher ros-humble-joint-state-publisher-gui ros-humble-rviz2`

## 12. Build Instructions
`mkdir -p ~/fundamentals_ws/src && cd ~/fundamentals_ws/src` -> clone repo -> `cd ~/fundamentals_ws && colcon build --symlink-install && source install/setup.bash`

## 13. Execution Instructions
- `ros2 run turtlesim turtlesim_node` & `ros2 run my_robot_controller turtle_controller`
- `ros2 launch my_prac display.launch.py`
- `ros2 run servo_pkg servo_controller`

## 14. Screenshots / Demo
Turtlesim trajectory and RViz2 URDF screenshots can be added to `docs/`.

## 15. Current Status
- **Implemented:** 11 Python scripts demonstrating procedural and OOP ROS2 nodes, publishers, subscribers, service clients, URDF visualization (`display.launch.py`), and `servo_controller`.
- **Planned:** Hardware serial bridge (UART/micro-ROS) for physical PWM servo actuation.

## 16. Future Improvements
- Add custom `.msg` and `.srv` interface packages to demonstrate custom IDL compilation.
- Add automated `pytest` node verification tests.
