import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String
from visualization_msgs.msg import MarkerArray, Marker
from moveit_msgs.msg import Grasp
from cv_bridge import CvBridge
import cv2
import numpy as np
import torch

class GraspNetNode(Node):
    def __init__(self):
        super().__init__("graspnet_node")
        
        # 读取配置
        self.declare_parameter("model_path", "models/graspnet_default.pt")
        self.declare_parameter("num_grasps", 5)
        self.declare_parameter("grasp_threshold", 0.8)
        
        self.model_path = self.get_parameter("model_path").get_parameter_value().string_value
        self.num_grasps = self.get_parameter("num_grasps").get_parameter_value().integer_value
        self.grasp_threshold = self.get_parameter("grasp_threshold").get_parameter_value().double_value
        
        # 加载GraspNet模型
        self.load_graspnet_model()
        
        # 订阅相机图像
        self.image_subscription = self.create_subscription(
            Image, "camera/image_raw", self.image_callback, 10
        )
        
        # 订阅物体位姿
        self.pose_subscription = self.create_subscription(
            PoseStamped, "object_pose", self.pose_callback, 10
        )
        
        # 发布抓取姿态
        self.grasp_publisher = self.create_publisher(
            Grasp, "grasp_pose", 10
        )
        
        # 发布可视化标记
        self.marker_publisher = self.create_publisher(
            MarkerArray, "grasp_markers", 10
        )
        
        self.bridge = CvBridge()
        self.object_pose = PoseStamped()
        self.get_logger().info("GraspNet Node initialized")
    
    def load_graspnet_model(self):
        # 加载GraspNet模型
        try:
            # 这里假设使用PyTorch模型
            self.model = torch.load(self.model_path, weights_only=True)
            self.model.eval()
            self.get_logger().info(f"Loaded GraspNet model: {self.model_path}")
        except Exception as e:
            self.get_logger().error(f"Failed to load GraspNet model: {str(e)}")
            self.model = None
    
    def pose_callback(self, msg):
        # 存储物体位姿
        self.object_pose = msg
    
    def image_callback(self, msg):
        try:
            # 检查模型是否已加载
            if self.model is None:
                self.get_logger().error("GraspNet model not loaded, skipping grasp generation")
                return
            
            # 转换ROS图像到OpenCV格式
            image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
            
            # 使用GraspNet生成抓取姿态
            grasp_msg = Grasp()
            grasp_msg.grasp_pose.header = msg.header
            
            # 实际项目中应使用真实的GraspNet模型
            # 这里使用模拟结果
            # grasp_pose = self.generate_grasp(image)
            # grasp_msg.grasp_pose.pose.position.x = grasp_pose[0]
            # grasp_msg.grasp_pose.pose.position.y = grasp_pose[1]
            # grasp_msg.grasp_pose.pose.position.z = grasp_pose[2]
            # grasp_msg.grasp_pose.pose.orientation.x = grasp_pose[3]
            # grasp_msg.grasp_pose.pose.orientation.y = grasp_pose[4]
            # grasp_msg.grasp_pose.pose.orientation.z = grasp_pose[5]
            # grasp_msg.grasp_pose.pose.orientation.w = grasp_pose[6]
            
            # 模拟GraspNet抓取姿态生成结果
            grasp_msg.grasp_pose.pose.position.x = self.object_pose.pose.position.x - 0.1
            grasp_msg.grasp_pose.pose.position.y = self.object_pose.pose.position.y
            grasp_msg.grasp_pose.pose.position.z = self.object_pose.pose.position.z
            grasp_msg.grasp_pose.pose.orientation.w = 1.0
            
            # 设置抓取参数
            grasp_msg.pre_grasp_approach.direction.vector.x = 1.0
            grasp_msg.pre_grasp_approach.min_distance = 0.05
            grasp_msg.pre_grasp_approach.desired_distance = 0.15
            
            grasp_msg.post_grasp_retreat.direction.vector.x = -1.0
            grasp_msg.post_grasp_retreat.min_distance = 0.1
            grasp_msg.post_grasp_retreat.desired_distance = 0.2
            
            # 发布抓取姿态
            self.grasp_publisher.publish(grasp_msg)
            
            # 发布可视化标记
            self.publish_markers(grasp_msg)
            
        except Exception as e:
            self.get_logger().error(f"Error: {str(e)}")
    
    def generate_grasp(self, image):
        # 使用GraspNet模型生成抓取姿态
        # 实际项目中应实现真实的抓取规划算法
        # 这里返回模拟结果
        return [self.object_pose.pose.position.x - 0.1, self.object_pose.pose.position.y, self.object_pose.pose.position.z, 0.0, 0.0, 0.0, 1.0]
    
    def publish_markers(self, grasp):
        marker_array = MarkerArray()
        
        # 创建抓取姿态标记
        marker = Marker()
        marker.header = grasp.grasp_pose.header
        marker.ns = "grasp_pose"
        marker.id = 0
        marker.type = Marker.MESH_RESOURCE
        marker.action = Marker.ADD
        marker.pose = grasp.grasp_pose.pose
        marker.scale.x = 1.0
        marker.scale.y = 1.0
        marker.scale.z = 1.0
        marker.color.r = 0.0
        marker.color.g = 1.0
        marker.color.b = 0.0
        marker.color.a = 0.5
        marker.mesh_resource = "package://mobile_arm_grasping/meshes/robotiq_2f_85.stl"
        marker_array.markers.append(marker)
        
        self.marker_publisher.publish(marker_array)

def main(args=None):
    rclpy.init(args=args)
    graspnet_node = GraspNetNode()
    rclpy.spin(graspnet_node)
    graspnet_node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()