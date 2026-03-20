#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Bool
from geometry_msgs.msg import Twist
class DistanceSensor(Node):

    def __init__(self):
        super().__init__('distance_sensor')

        self.battery_publisher = self.create_publisher(
        Float32,
        '/distance',
        10
        )
        self.cmd_vel_sub = self.create_subscription(
            Twist, '/cmd_vel', self.cmd_vel_callback, 10)

        self.timer = self.create_timer(0.2, self.update_battery)
        self.distance = 3.0
        self.is_moving = 0.0

        self.get_logger().info('Sensor Node started - Initial distance 3 meters')

    def cmd_vel_callback(self, msg):
        if msg.linear.x != 0:
            self.is_moving = msg.linear.x / abs(msg.linear.x)
        else:
            self.is_moving = 0.0


    def update_battery(self):
        self.distance -= 0.2 * self.is_moving / 5

        # Публикуем текущий уровень
        msg = Float32()
        msg.data = max(min(self.distance, 3.0), 0.0)
        self.battery_publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = DistanceSensor()
    rclpy.spin(node)
    rclpy.shutdown()
if __name__ == '__main__':
    main()