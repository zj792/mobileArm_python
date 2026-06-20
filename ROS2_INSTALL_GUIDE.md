# ROS2 Windows安装指南

## 1. 下载ROS2 Humble Hawksbill

访问以下链接下载ROS2 Humble for Windows:
https://github.com/ros2/ros2/releases/download/release-humble-20241205/ros2-humble-20241205-windows-release-amd64.zip

或者从官方文档获取最新版本:
https://docs.ros.org/en/humble/Installation/Windows-Install-Binaries.html

## 2. 安装步骤

### 解压文件
- 将下载的zip文件解压到 `C:\dev\ros2_humble\` (推荐路径)
- 或者你选择的任何目录

### 设置环境变量
打开PowerShell或命令提示符，运行以下命令设置环境：

```powershell
# 设置ROS2环境 (根据你的安装路径调整)
. C:\dev\ros2_humble\setup.ps1

# 或者使用批处理文件
call C:\dev\ros2_humble\setup.bat
```

### 验证安装
```powershell
ros2 --version
```

应该显示类似: `ros2 iron 2.0.0`

## 3. 安装依赖包

安装项目所需的Python包：

```bash
# 激活你的Python环境 (如果使用conda)
conda activate your_env

# 安装ROS2 Python包
pip install rclpy sensor_msgs cv_bridge geometry_msgs std_msgs visualization_msgs moveit_msgs std_srvs

# 安装其他依赖
pip install opencv-python ultralytics torch torchvision scipy pyyaml
```

## 4. 构建和运行项目

### 构建项目
```bash
# 在项目根目录
colcon build --packages-select mobile_arm_grasping
```

### 设置环境
```bash
# 设置ROS2环境
. C:\dev\ros2_humble\setup.ps1

# 设置项目环境
. install/setup.ps1
```

### 启动系统
```bash
ros2 launch mobile_arm_grasping grasping_system.launch.py
```

## 故障排除

### 如果遇到权限问题
- 以管理员身份运行PowerShell
- 或使用非管理员安装路径

### 如果遇到Python包安装问题
- 确保使用与ROS2兼容的Python版本 (3.8-3.11推荐)
- 考虑使用venv创建虚拟环境

### 如果遇到构建问题
- 确保所有依赖都已安装
- 检查package.xml中的依赖声明

## 快速测试

运行环境检查脚本：
```bash
python test_environment.py
```

这将检查所有必要的组件是否正确安装。