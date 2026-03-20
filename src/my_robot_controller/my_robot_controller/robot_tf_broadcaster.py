import math
from tf2_ros import TransformBroadcaster
from tf_transformations import quaternion_from_euler

class RobotTFBroadcaster(Node):
    def __init__(self):
        super().__init__('robot_tf_broadcaster')
        self.tf_broadcaster = TransformBroadcaster(self)
        self.timer = self.create_timer(0.1, self.broadcast_timer_callback)
        self.time_start = self.get_clock().now()
    
    def broadcast_timer_callback(self):
        # Вычислить позицию на круге
        t = (self.get_clock().now() - self.time_start).nanoseconds / 1e9
        angle = 2 * math.pi * t / 30.0  # один оборот за 30 сек
        
        x = 2.0 * math.cos(angle)
        y = 2.0 * math.sin(angle)

        transforms = []

        # 1. Камера: 20 см впереди, 15 см вверх
        t_camera = TransformStamped()
        t_camera.header.stamp = self.get_clock().now().to_msg()
        t_camera.header.frame_id = 'base_link'
        t_camera.child_frame_id = 'camera_link'

        t_camera.transform.translation.x = x + 0.2 * math.cos(angle)
        t_camera.transform.translation.y = y
        t_camera.transform.translation.z = 0.15

        # Без вращения (quaternion: x=0, y=0, z=0, w=1)
        q = quaternion_from_euler(0, 0, angle)
        t_camera.transform.rotation.x = q[0]
        t_camera.transform.rotation.y = q[1]
        t_camera.transform.rotation.z = q[2]
        t_camera.transform.rotation.w = q[3]

        transforms.append(t_camera)
        # 2. Лидар: в центре, 10 см вверх
        t_lidar = TransformStamped()
        t_lidar.header.stamp = self.get_clock().now().to_msg()
        t_lidar.header.frame_id = 'base_link'
        t_lidar.child_frame_id = 'lidar_link'

        t_lidar.transform.translation.x = x
        t_lidar.transform.translation.y = y
        t_lidar.transform.translation.z = 0.1

        t_lidar.transform.rotation.x = q[0]
        t_lidar.transform.rotation.y = q[1]
        t_lidar.transform.rotation.z = q[2]
        t_lidar.transform.rotation.w = q[3]

        transforms.append(t_lidar)

        # 3. IMU: в центре, 5 см вверх
        t_imu = TransformStamped()
        t_imu.header.stamp = self.get_clock().now().to_msg()
        t_imu.header.frame_id = 'base_link'
        t_imu.child_frame_id = 'imu_link'

        t_imu.transform.translation.x = x
        t_imu.transform.translation.y = y
        t_imu.transform.translation.z = 0.05

        t_imu.transform.rotation.x = q[0]
        t_imu.transform.rotation.y = q[1]
        t_imu.transform.rotation.z = q[2]
        t_imu.transform.rotation.w = q[3]

        transforms.append(t_imu)

        # Публикуем все трансформации одним вызовом
        self.tf_static_broadcaster.sendTransform(transforms)

        self.get_logger().info('Published: base_link → camera_link')
        self.get_logger().info('Published: base_link → lidar_link')
        self.get_logger().info('Published: base_link → imu_link')


def main(args=None):
    rclpy.init(args=args)
    node = RobotTFBroadcaster()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
