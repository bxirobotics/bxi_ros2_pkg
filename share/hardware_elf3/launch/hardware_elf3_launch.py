from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription(
        [
            Node(
                package="hardware_elf3",
                executable="robot_diagnose.py",
                name="robot_diagnose",
                output="screen",
            ),
            Node(
                package="hardware_elf3",
                executable="hardware_elf3",
                name="hardware_elf3",
                output="screen",
                parameters=[
                    {"hardware_config/imu": True},
                    {"hardware_config/motor_pwr": True},
                    {"hardware_config/motor_disable": 0x60000000},
                    {"hardware_config/parallel_joint": True},
                ],
                emulate_tty=True,
            ),
        ]
    )
