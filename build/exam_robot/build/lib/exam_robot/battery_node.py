#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Bool
class BatteryNode(Node):
    """
    Симулятор батареи робота.
    Разряжается со временем, быстрее при движении.
    """

    def __init__(self):
        super().__init__('battery_node')

        # Начальные параметры
        self.battery_level = 100.0 # процент заряда
        # Publisher для уровня батареи
        self.battery_publisher = self.create_publisher(
        Float32,
        '/battery_level',
        10
        )

        self.timer = self.create_timer(1.0, self.update_battery)

        self.get_logger().info('Battery Node started - Initial charge 100%')

    def update_battery(self):
        """
        Обновление уровня батареи.
        """
        if self.battery_level <= 0.0:
            self.battery_level = 0.0
            self.get_logger().error('Battery depleted! Robot shutdown initiated')
            return
        
        discharge_rate = 1.0 # 1% в покое
        self.battery_level -= discharge_rate

        # Публикуем текущий уровень
        msg = Float32()
        msg.data = max(0.0, self.battery_level)
        self.battery_publisher.publish(msg)

        # Предупреждения о низком заряде
        if self.battery_level % 10.0 == 0 and self.battery_level > 0:
            self.get_logger().info(f'Current charge: {self.battery_level}%')
        elif self.battery_level == 0:
            self.get_logger().info(f'Please, charge the battery. Current charge{self.battery_level}%')

def main(args=None):
    rclpy.init(args=args)
    node = BatteryNode()
    rclpy.spin(node)
    rclpy.shutdown()
if __name__ == '__main__':
    main()