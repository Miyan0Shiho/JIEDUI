#!/bin/bash

# iAnctChinese Flutter测试运行脚本
# 2025-1-15 23:12:41 [Trae] 创建Flutter测试运行脚本

# 设置脚本在遇到错误时立即退出
set -e

# 获取脚本所在目录
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
REPORTS_DIR="$PROJECT_DIR/reports"

# 创建报告目录
mkdir -p "$REPORTS_DIR"

# 进入项目根目录
cd "$PROJECT_DIR"

echo "========================================"
echo "开始运行 iAnctChinese Flutter 测试"
echo "========================================"

# 运行所有Flutter测试（跳过集成测试）
echo "正在运行所有Flutter测试（跳过集成测试）..."
flutter test test/widget --coverage

# 检查测试结果
if [ $? -eq 0 ]; then
    echo "========================================"
    echo "所有Flutter测试通过!"
    echo "========================================"
else
    echo "========================================"
    echo "Flutter测试失败，请检查测试结果!"
    echo "========================================"
    exit 1
fi

# 生成测试报告
echo "正在生成测试报告..."
if [ -f "coverage/lcov.info" ]; then
    # 生成HTML覆盖率报告
    genhtml coverage/lcov.info -o "$REPORTS_DIR/flutter_coverage_html"
    echo "Flutter覆盖率报告已生成: $REPORTS_DIR/flutter_coverage_html/index.html"
else
    echo "警告: 未能生成Flutter覆盖率报告"
fi

echo "========================================"
echo "Flutter测试完成"
echo "========================================"