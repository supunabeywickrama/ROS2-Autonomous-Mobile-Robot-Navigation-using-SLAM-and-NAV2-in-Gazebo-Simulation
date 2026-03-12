# ROS2 Autonomous Mobile Robot Navigation using SLAM and NAV2 in Gazebo Simulation

## 🚗 Project Goal
Build a simulated robot that can:
1️⃣ Explore an unknown environment
2️⃣ Create a map using SLAM
3️⃣ Localize itself on the map
4️⃣ Plan the best path to a target
5️⃣ Navigate autonomously using NAV2

## 🧠 Technologies Used
| Technology | Purpose |
|------------|---------|
| ROS 2 | Robot communication framework |
| Gazebo | Robot simulation |
| RViz | Visualize robot and map |
| Navigation2 | Autonomous navigation |
| SLAM Toolbox | Mapping |
| TurtleBot3 | Simulation robot |

## 🗂 Project Phases
- Phase 1 — Environment Setup
- Phase 2 — Robot Simulation
- Phase 3 — SLAM Mapping
- Phase 4 — Map Saving
- Phase 5 — Localization
- Phase 6 — Autonomous Navigation
- Phase 7 — Path Planning Analysis
- Phase 8 — Advanced Improvements

---

## ⚙️ Phase 1 — Environment Setup
Install required packages:
```bash
sudo apt update
sudo apt install ros-jazzy-navigation2
sudo apt install ros-jazzy-nav2-bringup
sudo apt install ros-jazzy-slam-toolbox
sudo apt install ros-jazzy-turtlebot3*
```

Set TurtleBot model:
```bash
export TURTLEBOT3_MODEL=burger
```

Add permanently:
```bash
echo 'export TURTLEBOT3_MODEL=burger' >> ~/.bashrc
source ~/.bashrc
```

## 🤖 Phase 2 — Run Robot Simulation
Start Gazebo world:
```bash
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```
You will see the robot, environment, and sensors.

**Robot sensors simulated:**
- Lidar
- IMU
- Odometry

## 🗺 Phase 3 — SLAM Mapping
Start SLAM:
```bash
ros2 launch slam_toolbox online_async_launch.py use_sim_time:=True
```
Open RViz:
```bash
rviz2
```
You will see the laser scan, robot, and map building.

**Move Robot**
Open new terminal:
```bash
ros2 run turtlebot3_teleop teleop_keyboard
```
Use keyboard:
- W → forward
- S → backward
- A → left
- D → right

The robot explores the environment, and the map builds in real time.

## 💾 Phase 4 — Save the Map
After exploring the environment:
```bash
ros2 run nav2_map_server map_saver_cli -f ~/map
```
Files created:
- `map.yaml`
- `map.pgm`

These files represent the environment map.

## 📍 Phase 5 — Localization
The robot must determine its position in the map using the AMCL algorithm.

Launch localization:
```bash
ros2 launch nav2_bringup localization_launch.py map:=~/map.yaml use_sim_time:=True
```
The robot now knows its location.

## 🧭 Phase 6 — Autonomous Navigation
Start NAV2 navigation:
```bash
ros2 launch nav2_bringup navigation_launch.py use_sim_time:=True map:=~/map.yaml
```
Open RViz, click **2D Goal Pose**, and select a destination.
The robot will:
1️⃣ Calculate the path
2️⃣ Avoid obstacles
3️⃣ Reach the goal

## 🛣 Phase 7 — Path Planning
NAV2 uses two planners.

**Global Planner**
Finds the best path. Algorithm examples:
- A*
- Smac planner

Example route: Start → hallway → room → goal

**Local Planner**
Avoids dynamic obstacles. Example: DWB controller. The robot adjusts its movement.

## 📊 Phase 8 — Evaluate Performance
Measure:
| Metric | Description |
|--------|-------------|
| Navigation success rate | Reached goal |
| Path efficiency | Shortest path |
| Obstacle avoidance | Collision avoidance |
| Localization accuracy | Robot position error |

---

## 🗂 Example Project Folder
```text
ros2_autonomous_nav/
│
├── launch/
│   ├── navigation_launch.py
│   └── slam_launch.py
│
├── config/
│   └── nav2_params.yaml
│
├── maps/
│   ├── map.yaml
│   └── map.pgm
│
└── worlds/
    └── custom_world.world
```

---

## 🚀 Advanced Features (Optional)
After the basic system works, consider adding advanced features:

**1️⃣ Custom Gazebo Environment**
Create a custom world, such as a warehouse, hospital, or office.

**2️⃣ Dynamic Obstacle Simulation**
Add moving obstacles in Gazebo. The robot must navigate around them.

**3️⃣ AI Object Detection**
Use camera + AI (Example model: YOLOv8) to detect objects like humans, boxes, or chairs. The robot should stop if a person is detected.

**4️⃣ Autonomous Delivery Robot**
Robot mission: Start → pick location → drop location

## 🧪 Final Demo Scenario
Example:
Robot starts in warehouse ↓
Builds map using SLAM ↓
User selects goal ↓
Robot plans path ↓
Robot navigates autonomously

## 📊 Final Output
You should demonstrate:
- ✔ Map creation
- ✔ Autonomous navigation
- ✔ Path planning
- ✔ Obstacle avoidance