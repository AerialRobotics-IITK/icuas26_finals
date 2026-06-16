#!/usr/bin/env python3
import subprocess
import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool


class MissionLauncher(Node):
    def __init__(self):
        super().__init__('mission_launcher')
        self._launched = False
        self._sub = self.create_subscription(Bool, '/mission_start', self._on_mission_start, 10)
        self.get_logger().info('Waiting for /mission_start ...')

    def _on_mission_start(self, msg: Bool):
        if not msg.data or self._launched:
            return
        self._launched = True
        self.get_logger().info('Mission start received — launching nodes.')
        subprocess.Popen(['ros2', 'run', 'graph_traversal', 'bfs'])
        subprocess.Popen(['ros2', 'run', 'graph_traversal', 'move'])
        subprocess.Popen(['ros2', 'run', 'aruco_mission_cpp', 'aruco_mission_node'])


def main():
    rclpy.init()
    node = MissionLauncher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
