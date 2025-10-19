# iAnctChinese 后端测试框架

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
├── docs/                       # 测试文档
│   └── test_configuration.md   # 测试配置指南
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

## 运行测试

### 运行所有测试

```bash
# 方法1: 使用Makefile
make test

# 方法2: 使用测试脚本
./run_all_tests.sh

# 方法3: 直接使用pytest
python -m pytest .

# 方法4: 使用Python脚本
python run_tests.py --backend
```

### 运行特定模块测试

```bash
# 运行单元测试
make test-unit
# 或
python -m pytest . -m unit

# 运行API测试
make test-api
# 或
python -m pytest . -m api

# 运行集成测试
make test-integration
# 或
python -m pytest . -m integration
```

### 生成覆盖率报告

```bash
# 生成HTML格式的覆盖率报告
make coverage
# 或
python -m pytest . --cov=. --cov-report=html

# 生成XML格式的覆盖率报告
python -m pytest . --cov=. --cov-report=xml

# 在终端中显示覆盖率
python -m pytest . --cov=.
```

## 测试类型

### 单元测试 (Unit Tests)
测试单个函数或类的方法，不依赖外部系统。

### API测试 (API Tests)
测试HTTP API端点，验证请求和响应。

### 集成测试 (Integration Tests)
测试多个组件之间的交互。

## 测试覆盖率目标

- 单元测试覆盖率: ≥ 80%
- API测试覆盖率: ≥ 90%
- 集成测试覆盖率: ≥ 70%

## 测试配置

详细配置信息请参考 [测试配置指南](docs/test_configuration.md)。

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