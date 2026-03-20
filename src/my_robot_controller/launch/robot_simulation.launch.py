from launch import LaunchDescription
from launch_ros.actions import Node
def generate_launch_description():
    """
    Генерирует описание запуска для симуляции робота.
    """
    return LaunchDescription([
    Node(
    package='my_robot_controller',
    executable='imu_simulator',
    name='imu_simulator0',
    output='screen' # вывод в консоль
    ),
    # Узел батареи
    Node(
    package='my_robot_controller',
    executable='imu_reader',
    name='imu_reader',
    output='screen' # вывод в консоль
    ),

    # Узел моторов
    Node(
    package='my_robot_controller',
    executable='encoder_simulator',
    name='encoder_simulator',
    output='screen'
    ),

    # Узел мониторинга
    Node(
    package='my_robot_controller',
    executable='wheel_odometry',
    name='wheel_odometry',
    output='screen'
    ),
    
    Node(
    package='my_robot_controller',
    executable='lidar_simulator',
    name='lidar_simulator',
    output='screen'
    ),

    Node(
    package='joint_state_publisher_gui',
    executable='joint_state_publisher_gui',
    name='joint_state_publisher_gui',
    output='screen'
    ),
    ])
