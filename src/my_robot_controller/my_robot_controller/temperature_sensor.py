#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Bool
class TemperatureSensorNode(Node):
    """
    Симулятор батареи робота.
    Разряжается со временем, быстрее при движении.
    """

    def __init__(self):
        super().__init__('battery_node')

        # Начальные параметры
        self.is_robot_moving = False # движется ли робот
        self.temperature = 25.0

        self.battery_publisher = self.create_publisher(
        Float32,
        '/temperature',
        10
        )

        # Subscriber для состояния моторов
        self.motor_subscriber = self.create_subscription(
        Bool,
        '/motor_state',
        self.motor_state_callback,
        10
        )

        # Таймер для разрядки батареи (каждые 2 секунды)
        self.timer = self.create_timer(2.0, self.update_battery)

        self.get_logger().info('Temperature sensor started - Initial temperature 25.0')

    def motor_state_callback(self, msg):
        """
        Получаем информацию о состоянии моторов.
        """
        self.is_robot_moving = msg.data
        state = "MOVING" if self.is_robot_moving else "IDLE"
        self.get_logger().info(f'Motor state changed: {state}')

    def update_battery(self):
        """
        Обновление уровня батареи.
        """
        if self.temperature >= 80.0:
            self.temperature = 80.0
            self.get_logger().error('Battery overheated!')
            return

        # Разрядка зависит от состояния моторов
        if self.is_robot_moving:
            discharge_rate = 2.0 # 5% при движении
            self.get_logger().warn('Battery heating (moving): +2 degrees')
        else:
            discharge_rate = -1.0 # 1% в покое

        self.temperature += discharge_rate
        self.temperature = min(max(25.0, self.temperature), 80.0)

        # Публикуем текущий уровень
        msg = Float32()
        msg.data = self.temperature
        self.battery_publisher.publish(msg)

        # Предупреждения о низком заряде
        if self.temperature > 70.0:
            self.get_logger().warn(f'High battery temperature! {self.temperature} degrees')
        else:
            self.get_logger().info(f'Battery temperature: {self.temperature} degrees')

def main(args=None):
    rclpy.init(args=args)
    node = TemperatureSensorNode()
    rclpy.spin(node)
    rclpy.shutdown()
if __name__ == '__main__':
    main()