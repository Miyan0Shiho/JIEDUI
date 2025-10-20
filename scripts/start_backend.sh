#!/bin/bash

# 启动后端服务并显示API访问地址
# 2025-1-15 23:12:41 [Trae] 创建启动后端服务脚本

# 设置默认值
HOST=${HOST:-0.0.0.0}
PORT=${PORT:-8000}

echo "正在启动后端服务..."
echo "监听地址: $HOST:$PORT"

# 获取本机IP地址
LOCAL_IP=""
if command -v ip >/dev/null 2>&1; then
    LOCAL_IP=$(ip addr show | grep 'inet ' | grep -v '127.0.0.1' | awk '{print $2}' | cut -d'/' -f1 | head -n 1)
elif command -v ifconfig >/dev/null 2>&1; then
    LOCAL_IP=$(ifconfig | grep 'inet ' | grep -v '127.0.0.1' | awk '{print $2}' | head -n 1)
fi

echo ""
echo "API访问地址:"
echo "  本地访问: http://localhost:$PORT/api/v1"
if [ -n "$LOCAL_IP" ]; then
    echo "  网络访问: http://$LOCAL_IP:$PORT/api/v1"
    echo ""
    echo "在移动设备上访问API时，请使用网络访问地址"
fi
echo ""

# 启动后端服务
cd /Users/liuminxuan/Desktop/projects/JIEDUI/backend/app
HOST=$HOST PORT=$PORT python3 main.py