#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
class Car(Node):
    """
    Узел-подписчик, который получает новости робота.
    """

    def __init__(self):
        super().__init__('car')

        # Создаём Subscriber
        self.subscriber_ = self.create_subscription(
        String, # тип сообщения
        'traffic_light', # имя топика
        self.callback_news, # функция обработки
        10 # размер очереди
        )

        self.get_logger().info('Начало поездки')

    def callback_news(self, msg):
        if msg.data == 'RED':
            self.get_logger().info('Остановка')
        elif msg.data == 'YELLOW':
            self.get_logger().info('Замедляюсь...')
        else:
            self.get_logger().info('Еду!')
        self.get_logger().info(f' Получена новость: {msg.data}')
def main(args=None):
    rclpy.init(args=args)
    node = Car()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
