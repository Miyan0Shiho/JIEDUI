#!/bin/bash

# iAnctChinese 测试运行脚本
# 2025-1-15 23:12:41 [Trae] 创建测试运行脚本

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
echo "开始运行 iAnctChinese 后端测试"
echo "========================================"

# 安装测试依赖
echo "正在安装测试依赖..."
pip install -r testing/requirements.txt

# 运行所有测试并生成覆盖率报告
echo "正在运行所有测试..."
python3 -m pytest testing/ -v --cov=. --cov-report=html:"$REPORTS_DIR/coverage_html" --cov-report=xml:"$REPORTS_DIR/coverage.xml" --junitxml="$REPORTS_DIR/test_results.xml"

# 检查测试结果
if [ $? -eq 0 ]; then
    echo "========================================"
    echo "所有测试通过!"
    echo "========================================"
else
    echo "========================================"
    echo "测试失败，请检查测试结果!"
    echo "========================================"
    exit 1
fi

# 生成测试报告
echo "正在生成测试报告..."
COVERAGE_REPORT="$REPORTS_DIR/coverage_html/index.html"
if [ -f "$COVERAGE_REPORT" ]; then
    echo "覆盖率报告已生成: $COVERAGE_REPORT"
else
    echo "警告: 未能生成覆盖率报告"
fi

# 显示测试结果摘要
echo "========================================"
echo "测试结果摘要:"
echo "========================================"
if [ -f "$REPORTS_DIR/test_results.xml" ]; then
    # 统计测试结果
    TOTAL_TESTS=$(grep -o 'tests="[0-9]*"' "$REPORTS_DIR/test_results.xml" | head -1 | grep -o '[0-9]*')
    FAILURES=$(grep -o 'failures="[0-9]*"' "$REPORTS_DIR/test_results.xml" | head -1 | grep -o '[0-9]*')
    ERRORS=$(grep -o 'errors="[0-9]*"' "$REPORTS_DIR/test_results.xml" | head -1 | grep -o '[0-9]*')
    
    echo "总测试数: ${TOTAL_TESTS:-0}"
    echo "失败数: ${FAILURES:-0}"
    echo "错误数: ${ERRORS:-0}"
else
    echo "未能生成测试结果摘要"
fi

echo "========================================"
echo "测试完成"
echo "========================================"