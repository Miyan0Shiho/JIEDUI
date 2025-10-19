# iAnctChinese 项目Makefile
# 2025-1-15 23:12:41 [Trae] 创建项目Makefile

# 项目目录
PROJECT_DIR := $(shell pwd)
BACKEND_DIR := $(PROJECT_DIR)/backend
FRONTEND_DIR := $(PROJECT_DIR)
TESTING_DIR := $(BACKEND_DIR)/testing
SCRIPTS_DIR := $(PROJECT_DIR)/scripts
REPORTS_DIR := $(PROJECT_DIR)/reports

# 默认目标
.DEFAULT_GOAL := help

# 帮助信息
.PHONY: help
help:
	@echo "iAnctChinese 项目Makefile"
	@echo ""
	@echo "使用方法:"
	@echo "  make [target]"
	@echo ""
	@echo "可用目标:"
	@echo "  help             - 显示此帮助信息"
	@echo "  install          - 安装项目依赖"
	@echo "  test             - 运行所有测试"
	@echo "  test-backend     - 运行后端测试"
	@echo "  test-frontend    - 运行前端(Flutter)测试"
	@echo "  test-unit        - 运行后端单元测试"
	@echo "  test-api         - 运行后端API测试"
	@echo "  test-integration - 运行后端集成测试"
	@echo "  coverage         - 生成测试覆盖率报告"
	@echo "  clean            - 清理测试缓存和报告"
	@echo "  report           - 生成测试报告"
	@echo "  run              - 运行开发服务器"

# 安装项目依赖
.PHONY: install
install:
	@echo "正在安装项目依赖..."
	# 安装后端依赖
	cd $(BACKEND_DIR) && pip install -r requirements.txt
	# 安装后端测试依赖
	cd $(TESTING_DIR) && pip install -r requirements.txt
	# 安装Flutter依赖
	cd $(FRONTEND_DIR) && flutter pub get
	@echo "项目依赖安装完成!"

# 运行所有测试
.PHONY: test
test: test-backend test-frontend
	@echo "所有测试运行完成!"

# 运行后端测试
.PHONY: test-backend
test-backend:
	@echo "正在运行后端测试..."
	cd $(TESTING_DIR) && ./run_all_tests.sh

# 运行前端(Flutter)测试
.PHONY: test-frontend
test-frontend:
	@echo "正在运行Flutter测试..."
	cd $(FRONTEND_DIR) && ./test/run_flutter_tests.sh

# 运行后端单元测试
.PHONY: test-unit
test-unit:
	@echo "正在运行后端单元测试..."
	cd $(TESTING_DIR) && python -m pytest . -m unit -v

# 运行后端API测试
.PHONY: test-api
test-api:
	@echo "正在运行后端API测试..."
	cd $(TESTING_DIR) && python -m pytest . -m api -v

# 运行后端集成测试
.PHONY: test-integration
test-integration:
	@echo "正在运行后端集成测试..."
	cd $(TESTING_DIR) && python -m pytest . -m integration -v

# 生成测试覆盖率报告
.PHONY: coverage
coverage:
	@echo "正在生成测试覆盖率报告..."
	cd $(TESTING_DIR) && python -m pytest . --cov=. --cov-report=html:$(REPORTS_DIR)/coverage_html --cov-report=xml:$(REPORTS_DIR)/coverage.xml

# 清理测试缓存和报告
.PHONY: clean
clean:
	@echo "正在清理测试缓存和报告..."
	rm -rf $(REPORTS_DIR)
	rm -rf $(TESTING_DIR)/.pytest_cache
	rm -rf $(TESTING_DIR)/__pycache__
	rm -rf $(FRONTEND_DIR)/coverage
	find $(BACKEND_DIR) -name "*.pyc" -delete
	find $(BACKEND_DIR) -name "__pycache__" -type d -exec rm -rf {} +
	@echo "清理完成!"

# 生成测试报告
.PHONY: report
report:
	@echo "正在生成测试报告..."
	cd $(SCRIPTS_DIR) && python3 generate_test_report.py

# 运行开发服务器
.PHONY: run
run:
	@echo "正在启动开发服务器..."
	cd $(BACKEND_DIR) && python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000