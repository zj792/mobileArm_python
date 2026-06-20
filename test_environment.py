#!/usr/bin/env python3
"""
ROS2环境测试脚本
用于验证ROS2安装和项目依赖
"""

import sys
import subprocess

def check_python_version():
    """检查Python版本"""
    print(f"Python版本: {sys.version}")
    if sys.version_info < (3, 8):
        print("错误: 需要Python 3.8或更高版本")
        return False
    return True

def check_ros2_environment():
    """检查ROS2环境"""
    try:
        result = subprocess.run(['ros2', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"ROS2版本: {result.stdout.strip()}")
            return True
        else:
            print("错误: ROS2未正确安装或环境未设置")
            return False
    except FileNotFoundError:
        print("错误: 找不到ros2命令，请确保ROS2已安装并设置环境变量")
        return False

def check_python_packages():
    """检查Python包"""
    required_packages = [
        'rclpy',
        'sensor_msgs',
        'cv_bridge',
        'numpy',
        'ultralytics',
        'torch',
        'torchvision',
        'scipy',
        'yaml'
    ]

    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package}")
            missing_packages.append(package)

    if missing_packages:
        print(f"\n缺少的包: {', '.join(missing_packages)}")
        print("请运行: pip install " + " ".join(missing_packages))
        return False
    return True

def test_project_structure():
    """检查项目结构"""
    import os
    required_files = [
        'setup.py',
        'package.xml',
        'mobile_arm_grasping/__init__.py',
        'mobile_arm_grasping/yolo_detection_node.py',
        'mobile_arm_grasping/foundation_pose_node.py',
        'mobile_arm_grasping/graspnet_node.py',
        'launch/grasping_system.launch.py'
    ]

    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
            print(f"✗ {file_path}")
        else:
            print(f"✓ {file_path}")

    if missing_files:
        print(f"\n缺少的文件: {missing_files}")
        return False
    return True

def main():
    print("=== ROS2移动臂抓取系统环境检查 ===\n")

    checks = [
        ("Python版本", check_python_version),
        ("ROS2环境", check_ros2_environment),
        ("Python包", check_python_packages),
        ("项目结构", test_project_structure)
    ]

    all_passed = True
    for check_name, check_func in checks:
        print(f"检查{check_name}...")
        if not check_func():
            all_passed = False
        print()

    if all_passed:
        print("✓ 所有检查通过！可以启动程序。")
        print("\n启动命令:")
        print("  ros2 launch mobile_arm_grasping grasping_system.launch.py")
    else:
        print("✗ 部分检查失败，请修复上述问题后再启动程序。")

if __name__ == "__main__":
    main()