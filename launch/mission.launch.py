from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='icuas26_finals',
            executable='mission_launcher.py',
            name='mission_launcher',
            output='screen',
        )
    ])
