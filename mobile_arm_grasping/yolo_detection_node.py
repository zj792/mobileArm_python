import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_msgs.msg import String
from cv_bridge import CvBridge
import cv2
import numpy as np
from ultralytics import YOLO

class YoloDetectionNode(Node):
    def __init__(self):
        super().__init__("yolo_detection_node")
        
        # 读取配置
        self.declare_parameter("model_path", "models/yolov8.pt")
        self.declare_parameter("confidence_threshold", 0.5)
        
        self.model_path = self.get_parameter("model_path").get_parameter_value().string_value
        self.confidence_threshold = self.get_parameter("confidence_threshold").get_parameter_value().double_value
        
        # 加载YOLOv8模型
        try:
            self.model = YOLO(self.model_path)
            self.get_logger().info(f"Loaded YOLOv8 model: {self.model_path}")
        except Exception as e:
            self.get_logger().error(f"Failed to load YOLOv8 model: {str(e)}")
            self.model = None
        
        # 订阅相机图像
        self.image_subscription = self.create_subscription(
            Image, "camera/image_raw", self.image_callback, 10
        )
        
        # 发布检测结果
        self.detection_publisher = self.create_publisher(
            String, "detection_results", 10
        )
        
        # 发布可视化结果
        self.visualization_publisher = self.create_publisher(
            Image, "detection_visualization", 10
        )
        
        self.bridge = CvBridge()
        self.get_logger().info("YOLO Detection Node initialized")
    
    def image_callback(self, msg):
        try:
            # 检查模型是否已加载
            if self.model is None:
                self.get_logger().error("YOLO model not loaded, skipping detection")
                return
            
            # 转换ROS图像到OpenCV格式
            image = self.bridge.imgmsg_to_cv2(msg, "bgr8")
            
            # 使用YOLOv8模型进行检测
            results = self.model(image, conf=self.confidence_threshold)
            
            # 处理检测结果
            detected_objects = []
            for result in results:
                for box in result.boxes:
                    class_id = int(box.cls[0])
                    class_name = result.names[class_id]
                    confidence = float(box.conf[0])
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    detected_objects.append((class_name, confidence, x1, y1, x2, y2))
            
            # 可视化检测结果
            for class_name, confidence, x1, y1, x2, y2 in detected_objects:
                cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
                label = f"{class_name} {confidence:.2f}"
                cv2.putText(image, label, (x1, y1 - 10),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
            
            # 发布检测结果
            detection_msg = String()
            detection_msg.data = f"Detected {len(detected_objects)} objects"
            self.detection_publisher.publish(detection_msg)
            
            # 发布可视化图像
            visualization_msg = self.bridge.cv2_to_imgmsg(image, "bgr8")
            visualization_msg.header = msg.header
            self.visualization_publisher.publish(visualization_msg)
            
        except Exception as e:
            self.get_logger().error(f"Error: {str(e)}")

def main(args=None):
    rclpy.init(args=args)
    yolo_detection_node = YoloDetectionNode()
    rclpy.spin(yolo_detection_node)
    yolo_detection_node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()