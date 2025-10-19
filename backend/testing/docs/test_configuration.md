# iAnctChinese 测试配置指南

## 目录结构

```
testing/
├── Makefile                    # Makefile测试命令
├── README.md                   # 测试说明文档
├── __init__.py                 # Python包初始化文件
├── base_test.py                # 测试基类
├── conftest.py                 # pytest配置文件
├── pytest.ini                  # pytest配置
├── requirements.txt            # 测试依赖
├── run_tests.py                # 测试运行脚本
├── run_all_tests.sh            # 自动化测试脚本
├── test_report_template.md     # 测试报告模板
├── test_utils.py               # 测试工具模块
├── test_data/                  # 测试数据
│   ├── __init__.py
│   └── sample_texts.json
├── test_segmentation_service.py # 分词服务单元测试
├── test_text_service.py         # 文本服务单元测试
├── test_annotation_service.py   # 标注服务单元测试
├── test_segmentation_api.py     # 分词API测试
├── test_text_api.py             # 文本API测试
└── test_annotation_api.py       # 标注API测试
```

## 配置文件说明

### pytest.ini
pytest配置文件，定义了测试文件模式、测试目录、详细输出选项、标记和日志配置。

### conftest.py
pytest配置文件，包含测试客户端fixture和数据库清理fixture。

### requirements.txt
测试依赖包列表，包括pytest、pytest-cov、pytest-asyncio、httpx和requests等。

### Makefile
包含常用的测试命令：
- `make test`: 运行所有测试
- `make test-unit`: 运行单元测试
- `make test-api`: 运行API测试
- `make coverage`: 生成覆盖率报告
- `make clean`: 清理测试缓存

## 测试运行方式

### 使用Makefile运行测试
```bash
# 进入testing目录
cd backend/testing

# 运行所有测试
make test

# 运行单元测试
make test-unit

# 运行API测试
make test-api

# 生成覆盖率报告
make coverage

# 查看帮助
make help
```

### 使用测试脚本运行测试
```bash
# 运行所有测试并生成报告
./run_all_tests.sh
```

### 使用Python脚本运行测试
```bash
# 运行后端测试
python run_tests.py --backend
```

## 测试数据

测试数据位于`test_data`目录中，目前包含：
- `sample_texts.json`: 示例文本数据

## 测试工具

### TestUtils类
提供测试辅助功能：
- `load_test_data()`: 加载测试数据
- `create_temp_text()`: 创建临时文本数据
- `assert_response_success()`: 断言响应成功

### BaseTestCase类
测试基类，提供通用测试功能：
- `assert_dict_contains()`: 断言字典包含子集
- `assert_response_format()`: 断言响应格式

## 测试标记

在测试中可以使用以下标记：
- `@pytest.mark.unit`: 单元测试
- `@pytest.mark.api`: API测试
- `@pytest.mark.integration`: 集成测试
- `@pytest.mark.slow`: 慢速测试

## 测试报告

测试报告模板位于`test_report_template.md`，包含测试概述、测试环境、详细测试结果、覆盖率报告、问题汇总和测试结论等部分。

## 最佳实践

1. 在编写新测试时，继承BaseTestCase类
2. 使用TestUtils类加载测试数据
3. 为不同的测试类型添加适当的标记
4. 确保测试数据的独立性和可重复性
5. 编写清晰的测试名称和断言信息
6. 定期运行测试并检查覆盖率