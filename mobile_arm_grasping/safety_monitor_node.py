import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String
from visualization_msgs.msg import MarkerArray, Marker
from cv_bridge import CvBridge
import cv2
import numpy as np

class SafetyMonitorNode(Node):
    def __init__(self):
        super().__init__("safety_monitor_node")
        
        # 读取配置
        self.declare_parameter("max_distance", 2.0)
        self.declare_parameter("min_distance", 0.1)
        
        self.max_distance = self.get_parameter("max_distance").get_parameter_value().double_value
        self.min_distance = self.get_parameter("min_distance").get_parameter_value().double_value
        
        # 订阅相机图像
        self.image_subscription = self.create_subscription(
            Image, "camera/image_raw", self.image_callback, 10
        )
        
        # 订阅物体位姿
        self.pose_subscription = self.create_subscription(
            PoseStamped, "object_pose", self.pose_callback, 10
        )
        
        # 发布安全状态
        self.safety_publisher = self.create_publisher(
            String, "safety_status", 10
        )
        
        # 发布可视化标记
        self.marker_publisher = self.create_publisher(
            MarkerArray, "safety_markers", 10
        )
        
        self.bridge = CvBridge()
        self.object_pose = PoseStamped()
        self.get_logger().info("Safety Monitor Node initialized")
    
    def pose_callback(self, msg):
        # 存储物体位姿
        self.object_pose = msg
    
    def image_callback(self, msg):
        try:
            # 转换ROS图像到OpenCV格式
            image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
            
            # 检查安全状态
            safety_status = self.check_safety()
            
            # 发布安全状态
            status_msg = String()
            status_msg.data = safety_status
            self.safety_publisher.publish(status_msg)
            
            # 发布可视化标记
            self.publish_markers(safety_status)
            
        except Exception as e:
            self.get_logger().error(f"Error: {str(e)}")
    
    def check_safety(self):
        # 检查物体距离是否在安全范围内
        distance = np.sqrt(
            self.object_pose.pose.position.x ** 2 +
            self.object_pose.pose.position.y ** 2 +
            self.object_pose.pose.position.z ** 2
        )
        
        if distance > self.max_distance:
            return "Object too far"
        elif distance < self.min_distance:
            return "Object too close"
        else:
            return "Safe"
    
    def publish_markers(self, safety_status):
        marker_array = MarkerArray()
        
        # 创建安全状态标记
        marker = Marker()
        marker.header.frame_id = "base_link"
        marker.header.stamp = self.get_clock().now().to_msg()
        marker.ns = "safety_status"
        marker.id = 0
        marker.type = Marker.TEXT_VIEW_FACING
        marker.action = Marker.ADD
        marker.pose.position.x = 0.0
        marker.pose.position.y = 0.0
        marker.pose.position.z = 1.0
        marker.scale.z = 0.1
        
        if safety_status == "Safe":
            marker.color.r = 0.0
            marker.color.g = 1.0
            marker.color.b = 0.0
        else:
            marker.color.r = 1.0
            marker.color.g = 0.0
            marker.color.b = 0.0
        
        marker.color.a = 1.0
        marker.text = f"Safety: {safety_status}"
        marker_array.markers.append(marker)
        
        self.marker_publisher.publish(marker_array)

def main(args=None):
    rclpy.init(args=args)
    safety_monitor_node = SafetyMonitorNode()
    rclpy.spin(safety_monitor_node)
    safety_monitor_node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()