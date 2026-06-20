# ROS2移动臂抓取系统启动脚本 (PowerShell)

Write-Host "=== ROS2移动臂抓取系统启动脚本 ===" -ForegroundColor Green

# 检查ROS2环境
try {
    $ros2Version = & ros2 --version 2>$null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "ROS2版本: $ros2Version" -ForegroundColor Green
    } else {
        throw "ROS2命令失败"
    }
} catch {
    Write-Host "错误: 找不到ros2命令" -ForegroundColor Red
    Write-Host "请确保ROS2已正确安装并设置环境变量" -ForegroundColor Yellow
    Write-Host "可以运行: . C:\dev\ros2_humble\setup.ps1 (根据你的安装路径调整)" -ForegroundColor Yellow
    Read-Host "按Enter键退出"
    exit 1
}

# 检查工作目录
if (-not (Test-Path "mobile_arm_grasping")) {
    Write-Host "错误: 找不到mobile_arm_grasping包" -ForegroundColor Red
    Write-Host "请确保在正确的项目目录中运行此脚本" -ForegroundColor Yellow
    Read-Host "按Enter键退出"
    exit 1
}

# 构建包 (如果需要)
Write-Host "构建ROS2包..." -ForegroundColor Yellow
try {
    & colcon build --packages-select mobile_arm_grasping
    if ($LASTEXITCODE -ne 0) {
        Write-Host "构建失败，请检查错误信息" -ForegroundColor Red
        Read-Host "按Enter键退出"
        exit 1
    }
} catch {
    Write-Host "构建过程中出错: $($_.Exception.Message)" -ForegroundColor Red
    Read-Host "按Enter键退出"
    exit 1
}

# 设置环境
Write-Host "设置ROS2环境..." -ForegroundColor Yellow
if (Test-Path "install\setup.ps1") {
    . .\install\setup.ps1
} elseif (Test-Path "install\setup.bat") {
    & .\install\setup.bat
} else {
    Write-Host "警告: 找不到setup脚本，可能需要手动设置环境" -ForegroundColor Yellow
}

# 启动系统
Write-Host "启动移动臂抓取系统..." -ForegroundColor Green
Write-Host "按Ctrl+C停止系统" -ForegroundColor Yellow

try {
    & ros2 launch mobile_arm_grasping grasping_system.launch.py
} catch {
    Write-Host "启动失败: $($_.Exception.Message)" -ForegroundColor Red
}

Read-Host "按Enter键退出"