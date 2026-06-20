from setuptools import setup, find_packages

package_name = 'mobile_arm_grasping'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(),
    package_dir={'': '.'},
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools', 'rclpy', 'sensor_msgs', 'std_msgs', 'geometry_msgs', 'visualization_msgs', 'moveit_msgs', 'std_srvs', 'cv_bridge', 'opencv-python', 'numpy', 'ultralytics', 'torch', 'torchvision', 'pytorch3d', 'moveit_commander', 'urx'],

    zip_safe=True,
    maintainer='Maintainer',
    maintainer_email='maintainer@example.com',
    description='Mobile arm outdoor visual guided grasping using YOLO+FoundationPose+GraspNet',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'yolo_detection_node = mobile_arm_grasping.yolo_detection_node:main',
            'foundation_pose_node = mobile_arm_grasping.foundation_pose_node:main',
            'graspnet_node = mobile_arm_grasping.graspnet_node:main',
            'grasp_execution_node = mobile_arm_grasping.grasp_execution_node:main',
            'safety_monitor_node = mobile_arm_grasping.safety_monitor_node:main',
            'moveit_planning_node = mobile_arm_grasping.moveit_planning_node:main',
            'ur5e_execution_node = mobile_arm_grasping.ur5e_execution_node:main',
        ],
    },
)