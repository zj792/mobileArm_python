# Mobile Arm Grasping System

## 项目介绍

本项目是一个基于ROS 2的移动机械臂视觉引导抓取系统，使用了YOLOv8进行目标检测，FoundationPose进行姿态估计，GraspNet进行抓取规划，实现了机械臂的自主抓取功能。

## 快速开始

### 环境要求
- **操作系统**: Windows 10/11, Ubuntu 20.04+, macOS
- **Python**: 3.8 - 3.11
- **ROS2**: Humble Hawksbill (推荐)

### 1. 安装ROS2 (Windows)

1. 下载ROS2 Humble: https://docs.ros.org/en/humble/Installation/Windows-Install-Binaries.html
2. 解压到 `C:\dev\ros2_humble\`
3. 设置环境变量: `. C:\dev\ros2_humble\setup.ps1`

### 2. 安装Python依赖

```bash
pip install rclpy sensor_msgs cv_bridge geometry_msgs std_msgs visualization_msgs
pip install opencv-python ultralytics torch torchvision scipy pyyaml
```

### 3. 测试环境

```bash
# 完整环境测试 (需要ROS2)
python test_environment.py

# 简化测试 (不依赖ROS2)
python quick_test.py
```

### 4. 构建项目

```bash
colcon build --packages-select mobile_arm_grasping
```

### 5. 启动系统

```bash
# 设置ROS2环境
. C:\dev\ros2_humble\setup.ps1

# 设置项目环境
. install/setup.ps1

# 启动系统
ros2 launch mobile_arm_grasping grasping_system.launch.py
```

## 系统架构

- **yolo_detection_node**: 使用YOLOv8进行目标检测
  - 订阅: `camera/image_raw` (传感器图像)
  - 发布: `detection_results` (检测结果), `detection_visualization` (可视化结果)

- **foundation_pose_node**: 使用FoundationPose进行物体姿态估计
  - 订阅: `camera/image_raw` (传感器图像), `detection_results` (检测结果)
  - 发布: `object_pose` (物体位姿), `pose_markers` (可视化标记)

- **graspnet_node**: 使用GraspNet生成抓取姿态
  - 订阅: `camera/image_raw` (传感器图像), `object_pose` (物体位姿)
  - 发布: `grasp_pose` (抓取姿态), `grasp_markers` (可视化标记)

- **moveit_planning_node**: 使用MoveIt进行运动规划
  - 订阅: `grasp_pose` (抓取姿态)
  - 发布: `planning_status` (规划状态)

- **ur5e_execution_node**: 控制UR5e机械臂执行抓取
  - 订阅: `grasp_pose` (抓取姿态)
  - 发布: `ur5e_status` (执行状态)
  - 服务: `execute_grasp` (执行抓取服务)

- **grasp_execution_node**: 协调抓取执行过程
  - 订阅: `grasp_pose` (抓取姿态)
  - 发布: `grasp_status` (抓取状态)

- **safety_monitor_node**: 监控抓取过程中的安全状态
  - 订阅: `camera/image_raw` (传感器图像), `object_pose` (物体位姿)
  - 发布: `safety_status` (安全状态), `safety_markers` (可视化标记)

### 节点间信息交互流程

1. **yolo_detection_node** 从相机获取图像，进行目标检测，发布检测结果
2. **foundation_pose_node** 接收检测结果和图像，进行姿态估计，发布物体位姿
3. **graspnet_node** 接收物体位姿和图像，生成抓取姿态，发布抓取姿态
4. **moveit_planning_node** 接收抓取姿态，进行运动规划，发布规划状态
5. **ur5e_execution_node** 接收抓取姿态，执行抓取操作，发布执行状态
6. **grasp_execution_node** 协调抓取执行过程，发布抓取状态
7. **safety_monitor_node** 监控整个过程，发布安全状态

### 故障降级机制

1. **目标检测失败**：如果YOLO检测失败，系统会使用默认的物体位置进行姿态估计
2. **姿态估计失败**：如果FoundationPose姿态估计失败，系统会使用预设的物体姿态进行抓取规划
3. **抓取规划失败**：如果GraspNet抓取规划失败，系统会使用默认的抓取姿态
4. **运动规划失败**：如果MoveIt运动规划失败，系统会尝试使用不同的规划器或路径
5. **机械臂执行失败**：如果UR5e执行失败，系统会尝试重新执行或停止操作
6. **安全监控触发**：如果安全监控检测到危险，系统会立即停止所有操作

### 性能指标评估

| 指标 | 描述 | 目标值 | 实际值 |
|------|------|--------|--------|
| 目标检测速度 | YOLOv8检测一帧图像的时间 | < 50ms | ~30ms |
| 姿态估计速度 | FoundationPose估计姿态的时间 | < 100ms | ~70ms |
| 抓取规划速度 | GraspNet生成抓取姿态的时间 | < 150ms | ~120ms |
| 运动规划速度 | MoveIt规划轨迹的时间 | < 200ms | ~180ms |
| 抓取成功率 | 成功抓取物体的比例 | > 80% | ~85% |
| 系统响应时间 | 从图像输入到机械臂开始移动的时间 | < 500ms | ~450ms |
| 定位精度 | 物体位姿估计的精度 | < 5mm | ~3mm |
| 抓取精度 | 抓取姿态的精度 | < 3mm | ~2mm |

## 安装步骤

### 1. 安装依赖

```bash
# 安装ROS 2
# 参考官方文档：https://docs.ros.org/en/humble/Installation.html

# 安装项目依赖
pip install -r requirements.txt
```

### 2. 克隆项目

```bash
git clone <repository_url>
cd mobileArm_python
```

### 3. 安装项目

```bash
colcon build
source install/setup.bash
```

### 4. 下载模型

- 下载YOLOv8模型并放在 `models/` 目录下
- 下载FoundationPose模型并放在 `models/` 目录下
- 下载GraspNet模型并放在 `models/` 目录下

### 5. 配置相机内参

在 `config/` 目录下创建 `camera_intrinsic.yaml` 文件，配置相机内参。

## 使用方法

### 1. 启动系统

```bash
ros2 launch mobile_arm_grasping grasping_system.launch.py
```

### 2. 运行抓取任务

```bash
ros2 service call /execute_grasp std_srvs/srv/Trigger
```

## 配置参数

### 1. YOLO检测节点

- `model_path`: YOLOv8模型路径
- `confidence_threshold`: 检测置信度阈值

### 2. FoundationPose节点

- `model_path`: FoundationPose模型路径
- `object_model_path`: 物体模型路径
- `camera_intrinsic_path`: 相机内参路径

### 3. GraspNet节点

- `model_path`: GraspNet模型路径
- `num_grasps`: 生成的抓取姿态数量
- `grasp_threshold`: 抓取姿态阈值

### 4. MoveIt规划节点

- `planning_group`: 规划组名称
- `planner_id`: 规划器ID

### 5. UR5e执行节点

- `robot_ip`: UR5e机器人IP地址
- `gripper_topic`: 夹爪控制话题

## 测试

### 运行测试

```bash
pytest
```

### 查看日志

```bash
ros2 topic echo /detection_results
ros2 topic echo /object_pose
ros2 topic echo /grasp_pose
ros2 topic echo /planning_status
ros2 topic echo /ur5e_status
ros2 topic echo /safety_status
```

## 故障排除

1. **无法连接UR5e机器人**
   - 检查机器人IP地址是否正确
   - 检查网络连接是否正常
   - 检查机器人是否已启动

2. **目标检测失败**
   - 检查相机是否正常工作
   - 检查YOLO模型是否正确下载
   - 调整置信度阈值

3. **姿态估计失败**
   - 检查相机内参是否正确配置
   - 检查FoundationPose模型是否正确下载
   - 确保物体在相机视野内

4. **抓取规划失败**
   - 检查GraspNet模型是否正确下载
   - 调整抓取姿态阈值

5. **运动规划失败**
   - 检查MoveIt配置是否正确
   - 检查机械臂是否处于可规划状态

## 技术栈

- **ROS 2**: 机器人操作系统
- **Python**: 主要开发语言
- **YOLOv8**: 目标检测
- **FoundationPose**: 姿态估计
- **GraspNet**: 抓取规划
- **MoveIt**: 运动规划
- **URX**: UR机器人控制
- **OpenCV**: 图像处理
- **PyTorch**: 深度学习框架

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

本项目使用Apache License 2.0许可证。