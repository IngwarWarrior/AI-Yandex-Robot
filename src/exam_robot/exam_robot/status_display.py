#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Bool
from std_msgs.msg import String as StdString
from geometry_msgs.msg import Twist
class StatusDisplay(Node):

    def __init__(self):
        super().__init__('status_display')

        self.battery_sub = self.create_subscription(
        Float32,
        '/battery_level', self.bat_callback,
        10
        )
        self.distance_sub = self.create_subscription(
            Float32, '/distance', self.distance_callback, 10)
        
        self.battery_publisher = self.create_publisher(
        StdString,
        '/robot_status',
        10
        )

        self.timer = self.create_timer(0.5, self.update_battery)
        self.distance = 3.0
        self.battery = 100
        self.is_moving = 0
        self.st = "ALL OK"

        self.get_logger().info('Display Node started - Initial status ALL OK')

    def distance_callback(self, msg):
        self.distance = msg.data

    def bat_callback(self, msg):
        self.battery = msg.data

    def update_battery(self):
        st = self.st
        if self.distance >= 1.0 and self.battery >= 20:
            self.st = 'ALL OK'
        elif self.battery < 10 and self.distance < 0.7:
            self.st = 'CRITICAL'
        elif 0.7 <= self.distance < 1:
            self.st = 'WARNING: Obstacle close'
        elif 10 <= self.battery < 20:
            self.st = 'WARNING: Low battery'

        msg = StdString()
        msg.data = st
        self.battery_publisher.publish(msg)

        if self.st != st:
            self.get_logger().info(f'Changed status: "{st}" -> "{self.st}"')


def main(args=None):
    rclpy.init(args=args)
    node = StatusDisplay()
    rclpy.spin(node)
    rclpy.shutdown()
if __name__ == '__main__':
    main()