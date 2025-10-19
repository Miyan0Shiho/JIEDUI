# iAnctChinese 测试Makefile
# 2025-1-15 23:12:41 [Trae] 创建测试Makefile

# 默认目标
.PHONY: help test test-unit test-api test-all coverage clean

# 帮助信息
help:
	@echo "iAnctChinese 测试命令"
	@echo "=================="
	@echo "make test         - 运行所有测试"
	@echo "make test-unit    - 运行单元测试"
	@echo "make test-api     - 运行API测试"
	@echo "make coverage     - 运行测试并生成覆盖率报告"
	@echo "make clean        - 清理测试缓存"

# 运行所有测试
test:
	@pytest -v

# 运行单元测试
test-unit:
	@pytest test_segmentation_service.py test_text_service.py test_annotation_service.py -v

# 运行API测试
test-api:
	@pytest test_segmentation_api.py test_text_api.py test_annotation_api.py -v

# 运行测试并生成覆盖率报告
coverage:
	@pytest --cov=app --cov-report=html --cov-report=term

# 清理测试缓存
clean:
	rm -rf .pytest_cache
	rm -rf __pycache__
	rm -rf */__pycache__
	rm -rf htmlcov
	rm -rf .coverage