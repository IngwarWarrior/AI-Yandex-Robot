#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Bool
from std_msgs.msg import String as StdString
from geometry_msgs.msg import Twist

class RobotController(Node):

    def __init__(self):
        super().__init__('robot_controller')

        self.st_sub = self.create_subscription(
        StdString,
        '/robot_status', self.st_callback,
        10
        )
        
        self.cmd_vel_publisher = self.create_publisher(
        Twist,
        '/cmd_vel',
        10
        )

        self.timer = self.create_timer(0.1, self.update_battery)
        self.x = 0.3

        self.st = "ALL OK"

        self.get_logger().info('Display Node started - Initial status ALL OK')

    def st_callback(self, msg):
        if self.st != msg.data:
            self.st = msg.data
            self.get_logger().info(f'Changed status: "{self.st}" -> "{msg}"')
            if self.st == 'ALL OK':
                self.get_logger().info(f'Linear.x = 0.3; angular.z = 0.0')
            elif self.st == 'WARNING: Low battery':
                self.get_logger().info(f'Linear.x = 0.1; angular.z = 0.0')
            elif self.st == "WARNING: Obstacle close":
                self.get_logger().info(f'Linear.x = 0.0; angular.z = 0.5')
            else:
                self.get_logger().info(f'Linear.x = 0.0; angular.z = 0.0')

    def update_battery(self):
        st = self.st
        x = 0.0
        z = 0.0
        if self.st == 'ALL OK':
            x = 0.3
        elif self.st == 'WARNING: Low battery':
            x = 0.1
        elif self.st == "WARNING: Obstacle close":
            y = 0.5

        # Публикуем текущий уровень
        msg = Twist()
        msg.linear.x = x
        msg.angular.z = z
        self.cmd_vel_publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = RobotController()
    rclpy.spin(node)
    rclpy.shutdown()
if __name__ == '__main__':
    main()