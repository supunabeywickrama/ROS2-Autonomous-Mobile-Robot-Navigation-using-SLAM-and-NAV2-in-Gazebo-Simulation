import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/supun/ROS2-Autonomous-Mobile-Robot-Navigation-using-SLAM-and-NAV2-in-Gazebo-Simulation/install/turtlebot3_example'
