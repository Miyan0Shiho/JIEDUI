# iAnctChinese 项目Makefile
# 2025-1-15 23:12:41 [Trae] 创建项目Makefile

# 项目目录
PROJECT_DIR := $(shell pwd)
BACKEND_DIR := $(PROJECT_DIR)/backend
FRONTEND_DIR := $(PROJECT_DIR)
TESTING_DIR := $(BACKEND_DIR)/testing
SCRIPTS_DIR := $(PROJECT_DIR)/scripts
REPORTS_DIR := $(PROJECT_DIR)/reports
MODEL_DIR := $(BACKEND_DIR)/model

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
	@echo "  test-segmentation - 测试分词功能"
	@echo "  coverage         - 生成测试覆盖率报告"
	@echo "  clean            - 清理测试缓存和报告"
	@echo "  report           - 生成测试报告"
	@echo "  run              - 运行开发服务器"
	@echo "  run-flutter-mobile - 在移动设备上运行Flutter应用"
	@echo "  setup-gitignore  - 确保模型目录被Git忽略"
	@echo "  get-ip           - 获取开发机器IP地址"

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
	# 下载Qwen模型权重
	@echo "正在下载Qwen模型权重..."
	cd $(PROJECT_DIR) && python3 download_model_weights.py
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

# 测试分词功能
.PHONY: test-segmentation
test-segmentation:
	@echo "正在测试分词功能..."
	cd $(PROJECT_DIR) && python3 test_qwen_segmenter.py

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
	cd $(PROJECT_DIR) && ./scripts/start_backend.sh

# 确保模型目录被Git忽略
.PHONY: setup-gitignore
setup-gitignore:
	@echo "确保模型目录被Git忽略..."
	@if [ ! -f .gitignore ]; then touch .gitignore; fi
	@grep -q "^backend/model" .gitignore || echo "backend/model/" >> .gitignore
	@grep -q "^backend/model/qwen3-0.6b" .gitignore || echo "backend/model/qwen3-0.6b/" >> .gitignore
	@echo "Git忽略规则已更新"

# 获取开发机器IP地址
.PHONY: get-ip
get-ip:
	@echo "开发机器IP地址:"
	@if command -v ip >/dev/null 2>&1; then \
		ip addr show | grep 'inet ' | grep -v '127.0.0.1' | awk '{print $$2}' | cut -d'/' -f1 | head -n 1; \
	elif command -v ifconfig >/dev/null 2>&1; then \
		ifconfig | grep 'inet ' | grep -v '127.0.0.1' | awk '{print $$2}' | head -n 1; \
	else \
		echo "无法获取IP地址"; \
	fi

# 在移动设备上运行Flutter应用
.PHONY: run-flutter-mobile
run-flutter-mobile:
	@echo "正在移动设备上运行Flutter应用..."
	cd $(PROJECT_DIR) && ./scripts/run_flutter_mobile.sh