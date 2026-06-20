import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String
from visualization_msgs.msg import MarkerArray, Marker
from cv_bridge import CvBridge
import cv2
import numpy as np
import torch
import yaml
from scipy.spatial.transform import Rotation as R

class FoundationPoseNode(Node):
    def __init__(self):
        super().__init__("foundation_pose_node")
        
        # 读取配置
        self.declare_parameter("model_path", "models/foundationpose_default.pt")
        self.declare_parameter("object_model_path", "models/object_model.obj")
        self.declare_parameter("camera_intrinsic_path", "config/camera_intrinsic.yaml")
        
        self.model_path = self.get_parameter("model_path").get_parameter_value().string_value
        self.object_model_path = self.get_parameter("object_model_path").get_parameter_value().string_value
        self.camera_intrinsic_path = self.get_parameter("camera_intrinsic_path").get_parameter_value().string_value
        
        # 加载FoundationPose模型
        self.load_foundation_pose_model()
        
        # 加载相机内参
        self.load_camera_intrinsic()
        
        # 订阅相机图像
        self.image_subscription = self.create_subscription(
            Image, "camera/image_raw", self.image_callback, 10
        )
        
        # 订阅检测结果
        self.detection_subscription = self.create_subscription(
            String, "detection_results", self.detection_callback, 10
        )
        
        # 发布位姿结果
        self.pose_publisher = self.create_publisher(
            PoseStamped, "object_pose", 10
        )
        
        # 发布可视化标记
        self.marker_publisher = self.create_publisher(
            MarkerArray, "pose_markers", 10
        )
        
        self.bridge = CvBridge()
        self.get_logger().info("FoundationPose Node initialized")
    
    def load_foundation_pose_model(self):
        # 加载FoundationPose模型
        try:
            # 这里假设使用PyTorch模型
            self.model = torch.load(self.model_path, weights_only=True)
            self.model.eval()
            self.get_logger().info(f"Loaded FoundationPose model: {self.model_path}")
        except Exception as e:
            self.get_logger().error(f"Failed to load FoundationPose model: {str(e)}")
            self.model = None
    
    def load_camera_intrinsic(self):
        # 加载相机内参
        try:
            with open(self.camera_intrinsic_path, 'r') as f:
                intrinsic_data = yaml.safe_load(f)
            self.camera_matrix = np.array(intrinsic_data['camera_matrix']['data']).reshape(3, 3)
            self.dist_coeffs = np.array(intrinsic_data['distortion_coefficients']['data'])
            self.get_logger().info(f"Loaded camera intrinsic: {self.camera_intrinsic_path}")
        except Exception as e:
            self.get_logger().error(f"Failed to load camera intrinsic: {str(e)}")
            # 使用默认相机内参
            self.camera_matrix = np.array([[600, 0, 320], [0, 600, 240], [0, 0, 1]])
            self.dist_coeffs = np.zeros(5)
    
    def detection_callback(self, msg):
        # 处理检测结果
        self.get_logger().info(f"Received detection: {msg.data}")
    
    def image_callback(self, msg):
        try:
            # 检查模型是否已加载
            if self.model is None:
                self.get_logger().error("FoundationPose model not loaded, skipping pose estimation")
                return
            
            # 转换ROS图像到OpenCV格式
            image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
            
            # 使用FoundationPose进行位姿估计
            pose_msg = PoseStamped()
            pose_msg.header = msg.header
            
            # 实际项目中应使用真实的FoundationPose模型
            # 这里使用模拟结果
            # pose = self.estimate_pose(image)
            # pose_msg.pose.position.x = pose[0]
            # pose_msg.pose.position.y = pose[1]
            # pose_msg.pose.position.z = pose[2]
            # pose_msg.pose.orientation.x = pose[3]
            # pose_msg.pose.orientation.y = pose[4]
            # pose_msg.pose.orientation.z = pose[5]
            # pose_msg.pose.orientation.w = pose[6]
            
            # 模拟FoundationPose位姿估计结果
            pose_msg.pose.position.x = 0.5
            pose_msg.pose.position.y = 0.0
            pose_msg.pose.position.z = 1.0
            pose_msg.pose.orientation.w = 1.0
            
            # 发布位姿结果
            self.pose_publisher.publish(pose_msg)
            
            # 发布可视化标记
            self.publish_markers(pose_msg)
            
        except Exception as e:
            self.get_logger().error(f"Error: {str(e)}")
    
    def estimate_pose(self, image):
        # 使用FoundationPose模型进行位姿估计
        # 实际项目中应实现真实的姿态估计算法
        # 这里返回模拟结果
        return [0.5, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0]
    
    def publish_markers(self, pose):
        marker_array = MarkerArray()
        
        # 创建坐标系标记
        marker = Marker()
        marker.header = pose.header
        marker.ns = "object_pose"
        marker.id = 0
        marker.type = Marker.ARROW
        marker.action = Marker.ADD
        marker.pose = pose.pose
        marker.scale.x = 0.2
        marker.scale.y = 0.05
        marker.scale.z = 0.05
        marker.color.r = 1.0
        marker.color.g = 0.0
        marker.color.b = 0.0
        marker.color.a = 1.0
        marker_array.markers.append(marker)
        
        self.marker_publisher.publish(marker_array)

def main(args=None):
    rclpy.init(args=args)
    foundation_pose_node = FoundationPoseNode()
    rclpy.spin(foundation_pose_node)
    foundation_pose_node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()