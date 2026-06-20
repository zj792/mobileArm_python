from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        # YOLO Detection Node
        Node(
            package='mobile_arm_grasping',
            executable='yolo_detection_node',
            name='yolo_detection_node',
            output='screen',
            parameters=[
                {'model_path': 'models/yolov8.pt'},
                {'confidence_threshold': 0.5}
            ]
        ),
        
        # FoundationPose Node
        Node(
            package='mobile_arm_grasping',
            executable='foundation_pose_node',
            name='foundation_pose_node',
            output='screen',
            parameters=[
                {'model_path': 'models/foundationpose_default.pt'},
                {'object_model_path': 'models/object_model.obj'},
                {'camera_intrinsic_path': 'config/camera_intrinsic.yaml'}
            ]
        ),
        
        # GraspNet Node
        Node(
            package='mobile_arm_grasping',
            executable='graspnet_node',
            name='graspnet_node',
            output='screen',
            parameters=[
                {'model_path': 'models/graspnet_default.pt'},
                {'num_grasps': 5},
                {'grasp_threshold': 0.8}
            ]
        ),
        
        # MoveIt Planning Node
        Node(
            package='mobile_arm_grasping',
            executable='moveit_planning_node',
            name='moveit_planning_node',
            output='screen'
        ),
        
        # UR5e Execution Node
        Node(
            package='mobile_arm_grasping',
            executable='ur5e_execution_node',
            name='ur5e_execution_node',
            output='screen'
        ),
        
        # Grasp Execution Node
        Node(
            package='mobile_arm_grasping',
            executable='grasp_execution_node',
            name='grasp_execution_node',
            output='screen'
        ),
        
        # Safety Monitor Node
        Node(
            package='mobile_arm_grasping',
            executable='safety_monitor_node',
            name='safety_monitor_node',
            output='screen'
        )
    ])
