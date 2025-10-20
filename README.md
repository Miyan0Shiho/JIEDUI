# iAnctChinese 古汉语智能标注平台

基于大语言模型的古汉语自动标注平台，支持自动分词和手动标注功能。

## 环境配置

### 开发环境要求

- Python 3.8+
- Flutter 3.0+
- pip
- Git

### 安装依赖

使用Makefile安装所有依赖：

```bash
make install
```

这将自动安装后端依赖、前端依赖，并下载Qwen3-0.6B模型权重到`backend/model/qwen3-0.6b`目录。

## 项目结构

```
├── backend/              # 后端服务
│   ├── app/             # FastAPI应用
│   │   ├── api/         # API路由
│   │   ├── core/        # 核心配置
│   │   ├── models/      # 数据模型
│   │   ├── schemas/     # 数据模式
│   │   ├── services/    # 业务逻辑
│   │   └── main.py      # 应用入口
│   └── testing/         # 后端测试
├── lib/                 # Flutter前端
│   ├── models/          # 数据模型
│   ├── screens/         # 页面组件
│   └── services/        # API服务
├── test/                # Flutter测试
├── model/               # 大语言模型文件
└── reports/             # 测试报告
```

## 环境要求

- Python 3.8+
- Flutter 3.0+
- FastAPI
- uvicorn
- pytest
- jieba分词库
- Ollama (可选，用于本地大模型推理)

## 快速开始

### 后端服务

使用Makefile启动后端服务：

```bash
make run
```

这将启动后端服务并显示API访问地址：
- 本地访问: http://localhost:8000/api/v1
- 网络访问: http://YOUR_IP:8000/api/v1

您也可以直接运行：

```bash
cd backend/app
python main.py
```

访问API文档：
```
http://localhost:8000/docs
```

### 前端应用

1. 安装Flutter依赖：
   ```bash
   flutter pub get
   ```

2. 启动应用：
   ```bash
   flutter run
   ```

### 在移动设备上运行Flutter应用

当在移动设备（模拟器或真机）上运行Flutter应用时，需要配置正确的API地址：

```bash
make run-flutter-mobile
```

这将自动获取开发机器IP地址，并在移动设备上运行Flutter应用，配置正确的API地址。

或者手动指定API地址：

```bash
flutter run --dart-define=API_BASE_URL=http://YOUR_MACHINE_IP:8000/api/v1
```

## 测试

### 后端测试

运行所有后端测试：
```bash
cd backend/testing
python -m pytest -v
```

测试包括：
- 文本管理API测试
- 分词服务API测试
- 标注服务API测试
- 各服务层单元测试

### 前端测试

运行所有Flutter测试：
```bash
bash test/run_flutter_tests.sh
```

测试包括：
- Widget测试
- 集成测试
- 单元测试

### 查看测试报告

后端测试报告：
- 终端输出显示测试结果

前端测试报告：
- HTML格式：`reports/flutter_coverage_html/index.html`
- 命令行输出显示测试结果

## API接口

### 文本管理
- `GET /api/v1/texts/` - 获取所有文本
- `POST /api/v1/texts/` - 创建新文本
- `GET /api/v1/texts/{text_id}` - 获取指定文本
- `PUT /api/v1/texts/{text_id}` - 更新指定文本
- `DELETE /api/v1/texts/{text_id}` - 删除指定文本

### 分词服务
- `POST /api/v1/segments/` - 创建分词结果
- `GET /api/v1/segments/{segment_id}` - 获取分词结果
- `PUT /api/v1/segments/{segment_id}` - 更新分词结果
- `DELETE /api/v1/segments/{segment_id}` - 删除分词结果

### 标注服务
- `POST /api/v1/annotations/` - 创建标注
- `GET /api/v1/annotations/{annotation_id}` - 获取标注
- `PUT /api/v1/annotations/{annotation_id}` - 更新标注
- `DELETE /api/v1/annotations/{annotation_id}` - 删除标注

## 配置

### 环境变量

后端服务支持以下环境变量：
- `DATABASE_URL` - 数据库连接URL
- `OLLAMA_BASE_URL` - Ollama服务基础URL
- `MODEL_NAME` - 使用的大模型名称
### 模型配置

项目集成了多种分词模型：
1. 基于规则的分词器
2. Jieba分词器
3. Ollama大模型分词器（Qwen3-0.6B）

## 开发指南

### 代码规范

- 后端遵循PEP8规范
- 前端遵循Dart规范
- 所有代码需通过测试

### 贡献流程

1. Fork项目
2. 创建功能分支
3. 提交更改
4. 编写测试
5. 发起Pull Request

## 故障排除

### 常见问题

1. **模块导入错误**
   - 确保在正确的目录下运行应用
   - 检查Python路径配置

2. **依赖安装失败**
   - 更新pip到最新版本
   - 使用国内镜像源加速下载

3. **API服务无法启动**
   - 检查端口是否被占用
   - 确认所有依赖已正确安装

### 支持

如有问题，请提交Issue或联系项目维护者。
>>>>>>> feature/latest-changes
