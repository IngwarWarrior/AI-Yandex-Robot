#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String # Импортируем тип сообщения

class TrafficLight(Node):
    """
    Узел-издатель, который публикует новости робота.
    """
    
    def __init__(self):
        super().__init__('traffic_light')
        self.publisher_ = self.create_publisher(String, 'traffic_light', 10)

        # Таймер для публикации каждые 0.5 секунды
        self.timer = self.create_timer(3, self.change_colour)

        # Счётчик сообщений
        self.counter = 0

        self.get_logger().info('Сетофор начинает работу!')

    def change_colour(self):
        msg = String()
        if self.counter % 3 == 0:
            msg.data = 'RED'
        elif self.counter % 3 == 1:
            msg.data = 'YELLOW'
        else:
            msg.data = 'GREEN'


        self.publisher_.publish(msg)
        self.get_logger().info(f'Публикую: {msg.data}')
        
        self.counter += 1

def main(args=None):
    rclpy.init(args=args)
    node = TrafficLight()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
