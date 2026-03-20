import os
from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():

    urdf_file = os.path.join(
        get_package_share_directory('exam_robot'),
        'urdf',
        'exam_robot.urdf'
        )

    # Читаем содержимое URDF
    with open(urdf_file, 'r') as file:
        robot_description = file.read()
    """
    Генерирует описание запуска для симуляции робота.
    """
    return LaunchDescription([
    Node(
    package='exam_robot',
    executable='battery_node',
    name='battery_node',
    output='screen' # вывод в консоль
    ),
    # Узел батареи
    Node(
    package='exam_robot',
    executable='distance_sensor',
    name='distance_sensor',
    output='screen' # вывод в консоль
    ),

    # Узел моторов
    Node(
    package='exam_robot',
    executable='status_display',
    name='status_display',
    output='screen'
    ),

    # Узел мониторинга
    Node(
    package='exam_robot',
    executable='robot_controller',
    name='robot_controller',
    output='screen'
    ),
    
    Node(
    package='robot_state_publisher',
    executable='robot_state_publisher',
    name='robot_state_publisher',
    output='screen',
    parameters=[{
    'robot_description': robot_description,
    }]
    )
    ])
