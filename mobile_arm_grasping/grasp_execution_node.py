import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String
from moveit_msgs.msg import Grasp

class GraspExecutionNode(Node):
    def __init__(self):
        super().__init__("grasp_execution_node")
        
        # 读取配置
        self.declare_parameter("robot_name", "ur5e")
        self.declare_parameter("gripper_name", "robotiq_2f_85")
        
        self.robot_name = self.get_parameter("robot_name").get_parameter_value().string_value
        self.gripper_name = self.get_parameter("gripper_name").get_parameter_value().string_value
        
        # 订阅抓取姿态
        self.grasp_subscription = self.create_subscription(
            Grasp, "grasp_pose", self.grasp_callback, 10
        )
        
        # 发布执行状态
        self.status_publisher = self.create_publisher(
            String, "grasp_status", 10
        )
        
        self.get_logger().info("Grasp Execution Node initialized")
    
    def grasp_callback(self, msg):
        try:
            # 执行抓取操作
            self.get_logger().info("Executing grasp...")
            
            # 模拟抓取执行过程
            # 实际项目中应与机器人控制器通信
            self.get_logger().info(f"Moving to pre-grasp position")
            self.get_logger().info(f"Opening gripper")
            self.get_logger().info(f"Moving to grasp position")
            self.get_logger().info(f"Closing gripper")
            self.get_logger().info(f"Lifting object")
            
            # 发布执行状态
            status_msg = String()
            status_msg.data = "Grasp completed successfully"
            self.status_publisher.publish(status_msg)
            
        except Exception as e:
            self.get_logger().error(f"Error: {str(e)}")
            
            # 发布错误状态
            status_msg = String()
            status_msg.data = f"Grasp failed: {str(e)}"
            self.status_publisher.publish(status_msg)

def main(args=None):
    rclpy.init(args=args)
    grasp_execution_node = GraspExecutionNode()
    rclpy.spin(grasp_execution_node)
    grasp_execution_node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()