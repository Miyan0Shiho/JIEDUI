#!/bin/bash

# iAnctChinese 完整测试运行脚本
# 2025-1-15 23:12:41 [Trae] 创建完整测试运行脚本

# 设置脚本在遇到错误时立即退出
set -e

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
REPORTS_DIR="$PROJECT_DIR/reports"

# 创建报告目录
mkdir -p "$REPORTS_DIR"

echo "========================================"
echo "开始运行 iAnctChinese 完整测试套件"
echo "========================================"

# 运行后端测试
echo "正在运行后端测试..."
cd "$PROJECT_DIR/backend/testing"
./run_all_tests.sh

# 检查后端测试结果
if [ $? -eq 0 ]; then
    echo "后端测试通过!"
else
    echo "后端测试失败!"
    exit 1
fi

# 运行Flutter测试
echo "正在运行Flutter测试..."
cd "$PROJECT_DIR"
./test/run_flutter_tests.sh

# 检查Flutter测试结果
if [ $? -eq 0 ]; then
    echo "Flutter测试通过!"
else
    echo "Flutter测试失败!"
    exit 1
fi

echo "========================================"
echo "所有测试完成!"
echo "========================================"