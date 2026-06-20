@echo off
REM ROS2移动臂抓取系统启动脚本 (Windows)

echo === ROS2移动臂抓取系统启动脚本 ===

REM 检查ROS2环境
where ros2 >nul 2>nul
if %errorlevel% neq 0 (
    echo 错误: 找不到ros2命令
    echo 请确保ROS2已正确安装并设置环境变量
    echo 可以运行: call C:\dev\ros2_humble\setup.bat (根据你的安装路径调整)
    pause
    exit /b 1
)

REM 显示ROS2版本
echo ROS2版本:
ros2 --version
echo.

REM 检查工作目录
if not exist "mobile_arm_grasping" (
    echo 错误: 找不到mobile_arm_grasping包
    echo 请确保在正确的项目目录中运行此脚本
    pause
    exit /b 1
)

REM 构建包 (如果需要)
echo 构建ROS2包...
colcon build --packages-select mobile_arm_grasping
if %errorlevel% neq 0 (
    echo 构建失败，请检查错误信息
    pause
    exit /b 1
)

REM 设置环境
call install\setup.bat

REM 启动系统
echo.
echo 启动移动臂抓取系统...
ros2 launch mobile_arm_grasping grasping_system.launch.py

pause