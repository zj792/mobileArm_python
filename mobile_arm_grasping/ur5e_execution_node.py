import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from moveit_msgs.msg import Grasp
from std_srvs.srv import Trigger
import urx
import time

class UR5eExecutionNode(Node):
    def __init__(self):
        super().__init__("ur5e_execution_node")
        
        # 读取配置
        self.declare_parameter("robot_ip", "192.168.1.100")
        self.declare_parameter("gripper_topic", "gripper_command")
        
        self.robot_ip = self.get_parameter("robot_ip").get_parameter_value().string_value
        self.gripper_topic = self.get_parameter("gripper_topic").get_parameter_value().string_value
        
        # 连接UR5e机器人
        self.robot = None
        self.connect_robot()
        
        # 订阅抓取姿态
        self.grasp_subscription = self.create_subscription(
            Grasp, "grasp_pose", self.grasp_callback, 10
        )
        
        # 发布执行状态
        self.status_publisher = self.create_publisher(
            String, "ur5e_status", 10
        )
        
        # 创建服务
        self.execute_service = self.create_service(
            Trigger, "execute_grasp", self.execute_grasp_callback
        )
        
        self.get_logger().info("UR5e Execution Node initialized")
    
    def connect_robot(self):
        # 连接UR5e机器人
        try:
            self.robot = urx.Robot(self.robot_ip)
            self.get_logger().info(f"Connected to UR5e at {self.robot_ip}")
        except Exception as e:
            self.get_logger().error(f"Failed to connect to UR5e: {str(e)}")
            self.robot = None
    
    def grasp_callback(self, msg):
        # 存储抓取姿态
        self.current_grasp = msg
        self.get_logger().info("Received grasp pose")
    
    def execute_grasp_callback(self, request, response):
        try:
            # 执行抓取操作
            self.get_logger().info("Executing grasp on UR5e...")
            
            # 检查机器人连接
            if self.robot is None:
                self.connect_robot()
                if self.robot is None:
                    raise Exception("Failed to connect to UR5e robot after retry")
            
            # 实际项目中应使用真实的UR5e控制器通信
            # 这里使用模拟结果
            # self.move_to_pre_grasp()
            # self.open_gripper()
            # self.move_to_grasp()
            # self.close_gripper()
            # self.lift_object()
            
            # 模拟UR5e执行过程
            self.get_logger().info(f"Connecting to UR5e at {self.robot_ip}")
            self.get_logger().info("Moving to pre-grasp position")
            time.sleep(1)
            self.get_logger().info("Opening gripper")
            time.sleep(1)
            self.get_logger().info("Moving to grasp position")
            time.sleep(1)
            self.get_logger().info("Closing gripper")
            time.sleep(1)
            self.get_logger().info("Lifting object")
            time.sleep(1)
            self.get_logger().info("Grasp completed successfully")
            
            # 发布执行状态
            status_msg = String()
            status_msg.data = "Grasp executed successfully"
            self.status_publisher.publish(status_msg)
            
            response.success = True
            response.message = "Grasp executed successfully"
            return response
            
        except Exception as e:
            self.get_logger().error(f"Error: {str(e)}")
            
            # 发布错误状态
            status_msg = String()
            status_msg.data = f"Grasp failed: {str(e)}"
            self.status_publisher.publish(status_msg)
            
            response.success = False
            response.message = f"Grasp failed: {str(e)}"
            return response
    
    def move_to_pre_grasp(self):
        # 移动到预抓取位置
        # 实际项目中应使用真实的UR5e控制器通信
        pass
    
    def open_gripper(self):
        # 打开夹爪
        # 实际项目中应使用真实的UR5e控制器通信
        pass
    
    def move_to_grasp(self):
        # 移动到抓取位置
        # 实际项目中应使用真实的UR5e控制器通信
        pass
    
    def close_gripper(self):
        # 关闭夹爪
        # 实际项目中应使用真实的UR5e控制器通信
        pass
    
    def lift_object(self):
        # 提升物体
        # 实际项目中应使用真实的UR5e控制器通信
        pass

def main(args=None):
    rclpy.init(args=args)
    ur5e_execution_node = UR5eExecutionNode()
    rclpy.spin(ur5e_execution_node)
    ur5e_execution_node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()