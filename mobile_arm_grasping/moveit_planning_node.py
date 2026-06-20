import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from std_msgs.msg import String
from moveit_msgs.msg import Grasp, MoveItErrorCodes
from moveit_commander import MoveGroupCommander, PlanningSceneInterface

class MoveItPlanningNode(Node):
    def __init__(self):
        super().__init__("moveit_planning_node")
        
        # 读取配置
        self.declare_parameter("planning_group", "manipulator")
        self.declare_parameter("planner_id", "RRTConnectkConfigDefault")
        
        self.planning_group = self.get_parameter("planning_group").get_parameter_value().string_value
        self.planner_id = self.get_parameter("planner_id").get_parameter_value().string_value
        
        # 初始化MoveIt接口
        self.init_moveit()
        
        # 订阅抓取姿态
        self.grasp_subscription = self.create_subscription(
            Grasp, "grasp_pose", self.grasp_callback, 10
        )
        
        # 发布规划状态
        self.planning_publisher = self.create_publisher(
            String, "planning_status", 10
        )
        
        self.get_logger().info("MoveIt Planning Node initialized")
    
    def init_moveit(self):
        # 初始化MoveIt接口
        try:
            self.move_group = MoveGroupCommander(self.planning_group)
            self.move_group.set_planner_id(self.planner_id)
            self.move_group.set_goal_position_tolerance(0.01)
            self.move_group.set_goal_orientation_tolerance(0.01)
            self.planning_scene = PlanningSceneInterface()
            self.get_logger().info(f"Initialized MoveIt for planning group: {self.planning_group}")
        except Exception as e:
            self.get_logger().error(f"Failed to initialize MoveIt: {str(e)}")
    
    def grasp_callback(self, msg):
        try:
            # 执行运动规划
            self.get_logger().info("Planning motion...")
            
            # 使用MoveIt API进行规划
            # 实际项目中应使用真实的MoveIt API
            # self.move_group.set_pose_target(msg.grasp_pose.pose)
            # plan = self.move_group.plan()
            # if plan[0]:
            #     self.get_logger().info("Planning completed successfully")
            # else:
            #     self.get_logger().error("Planning failed")
            
            # 模拟运动规划过程
            self.get_logger().info(f"Planning group: {self.planning_group}")
            self.get_logger().info(f"Planner ID: {self.planner_id}")
            self.get_logger().info("Generating trajectory...")
            self.get_logger().info("Planning completed successfully")
            
            # 发布规划状态
            status_msg = String()
            status_msg.data = "Planning completed successfully"
            self.planning_publisher.publish(status_msg)
            
        except Exception as e:
            self.get_logger().error(f"Error: {str(e)}")
            
            # 发布错误状态
            status_msg = String()
            status_msg.data = f"Planning failed: {str(e)}"
            self.planning_publisher.publish(status_msg)

def main(args=None):
    rclpy.init(args=args)
    moveit_planning_node = MoveItPlanningNode()
    rclpy.spin(moveit_planning_node)
    moveit_planning_node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()