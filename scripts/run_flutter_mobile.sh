#!/bin/bash

# 在移动设备上运行Flutter应用
# 2025-1-15 23:12:41 [Trae] 创建移动设备运行脚本

echo "正在获取开发机器IP地址..."

# 获取本机IP地址
LOCAL_IP=""
if command -v ip >/dev/null 2>&1; then
    LOCAL_IP=$(ip addr show | grep 'inet ' | grep -v '127.0.0.1' | awk '{print $2}' | cut -d'/' -f1 | head -n 1)
elif command -v ifconfig >/dev/null 2>&1; then
    LOCAL_IP=$(ifconfig | grep 'inet ' | grep -v '127.0.0.1' | awk '{print $2}' | head -n 1)
fi

if [ -z "$LOCAL_IP" ]; then
    echo "错误: 无法获取开发机器IP地址"
    exit 1
fi

echo "开发机器IP地址: $LOCAL_IP"
echo ""
echo "正在移动设备上运行Flutter应用..."
echo "API地址: http://$LOCAL_IP:8000/api/v1"
echo ""

# 在移动设备上运行Flutter应用
cd /Users/liuminxuan/Desktop/projects/JIEDUI
echo "执行命令: flutter run --dart-define=API_BASE_URL=http://$LOCAL_IP:8000/api/v1"
flutter run --dart-define=API_BASE_URL=http://$LOCAL_IP:8000/api/v1