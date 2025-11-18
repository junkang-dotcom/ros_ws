cmake_minimum_required(VERSION 3.0.2)
project(robbercorn_detector)

find_package(catkin REQUIRED COMPONENTS
  geometry_msgs
  obstacle_detector
  rospy
  sensor_msgs
  visualization_msgs
  std_msgs
)

catkin_package(
  CATKIN_DEPENDS geometry_msgs obstacle_detector sensor_msgs visualization_msgs std_msgs
)

catkin_install_python(PROGRAMS
  scripts/cone_detector_node.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
