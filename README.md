# iAnctChinese 古汉语大模型自动标注平台

这是一个基于大语言模型的古汉语自动标注平台，旨在为古汉语文本处理提供智能化解决方案。

## 项目结构

```
iAnctChinese/
├── lib/                      # Flutter前端应用
│   ├── main.dart             # 应用入口点
│   ├── models/               # 数据模型
│   ├── screens/              # 页面组件
│   ├── services/             # API服务
│   ├── providers/            # 状态管理
│   ├── widgets/              # 自定义组件
│   └── utils/                # 工具类
├── backend/                  # Python后端服务
├── model/                    # 大模型服务（Ollama）
├── database/                 # 数据库设计
├── testing/                  # 测试框架
├── deployment/               # 部署配置
└── docs/                     # 项目文档
```

## 技术栈

- 前端：Flutter (跨平台移动应用开发框架)
- 后端：Python + FastAPI (高性能Web框架)
- 模型服务：Ollama (大语言模型部署工具)
- 数据库：MongoDB (文档数据库) + Neo4j (图数据库)
- 测试框架：Pytest (Python测试框架)
- 部署：Docker + Docker Compose

## 前端开发进度

### 已完成
- [x] 主题和颜色方案设置
- [x] 响应式设计，包含侧边栏导航
- [x] 删除底部AppBar
- [x] 删除文本输入界面
- [x] 主页屏幕
- [x] 自动分词屏幕
- [x] 手动标注屏幕
- [x] 知识图谱屏幕
- [x] 数据模型类
- [x] API服务类
- [x] 依赖管理和代码分析
- [x] 应用成功运行在macOS上

### 待完成
- [ ] 状态管理（Provider）
- [ ] 自定义组件
- [ ] 工具类
- [ ] 单元测试
- [ ] 集成测试

## 快速开始

### 前端
```bash
flutter pub get
flutter run -d macos
```

### 后端
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 模型服务
需要安装并运行Ollama，然后加载适合古汉语处理的大模型。

## 开发规范

- 代码风格遵循Google Python Style Guide和阿里巴巴Java开发手册
- 所有功能都需要有对应的测试用例
- 使用Docker进行容器化部署
