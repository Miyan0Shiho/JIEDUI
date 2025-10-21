# 基于Flutter的中文文本处理平台前端实现详解

## 1. 项目概述

本文档详细阐述了基于Flutter框架开发的中文文本处理平台前端实现方案。该平台提供了自动分词和手动标注两大核心功能，旨在为用户提供便捷高效的中文文本处理工具。

### 1.1 技术栈
- **框架**: Flutter 3.x
- **语言**: Dart
- **状态管理**: 内置StatefulWidget
- **网络请求**: http包
- **文件处理**: file_picker, path_provider包

### 1.2 项目结构
```
lib/
├── config/
│   └── environment_config.dart  # 环境配置
├── main.dart                     # 应用入口
├── models/
│   └── text_model.dart           # 数据模型
├── screens/
│   ├── home_screen.dart          # 主页
│   ├── auto_segment_screen.dart  # 自动分词页面
│   └── manual_annotation_screen.dart  # 手动标注页面
└── services/
    └── api_service.dart          # API服务
```

## 2. 架构设计

### 2.1 整体架构
前端采用经典的分层架构模式，将UI展示、业务逻辑和数据访问分离：
- **表示层(View)**: 由各个屏幕(Screen)组件构成，负责UI渲染和用户交互
- **业务逻辑层(Business Logic)**: 在每个Screen的State中实现，处理用户操作和状态管理
- **数据访问层(Data Access)**: ApiService封装了所有HTTP请求，提供统一的数据接口

### 2.2 状态管理
采用Flutter内置的StatefulWidget进行状态管理：
- 每个页面都是一个独立的StatefulWidget
- 页面状态存储在对应的State对象中
- 通过setState方法更新UI

### 2.3 网络通信
- 使用http包进行RESTful API调用
- ApiService封装了所有API接口
- 异步处理网络请求，避免阻塞UI线程

## 3. 主要组件实现

### 3.1 应用入口 (main.dart)
应用入口文件配置了全局主题和路由：

```dart
void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: '中文文本处理平台',
      theme: ThemeData(
        // 配置应用主题颜色和样式
        primarySwatch: Colors.green,
        scaffoldBackgroundColor: const Color(0xFFF5F5DC), // 浅米色背景
        appBarTheme: const AppBarTheme(
          backgroundColor: Color(0xFF8B0000), // 暗红色AppBar
          titleTextStyle: TextStyle(
            color: Colors.white,
            fontSize: 20,
            fontWeight: FontWeight.bold,
          ),
        ),
        elevatedButtonTheme: ElevatedButtonThemeData(
          style: ElevatedButton.styleFrom(
            backgroundColor: const Color(0xFF8B0000), // 暗红色按钮
            foregroundColor: Colors.white,
            textStyle: const TextStyle(fontSize: 16),
          ),
        ),
      ),
      home: const HomeScreen(),
    );
  }
}
```

### 3.2 主页 (home_screen.dart)
主页采用了侧边导航栏和IndexedStack组合的方式实现多页面切换：

```dart
class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  int _selectedIndex = 0;

  // 页面列表
  static const List<Widget> _pages = <Widget>[
    _HomeContent(),
    AutoSegmentScreen(),
    ManualAnnotationScreen(),
  ];

  void _onItemTapped(int index) {
    setState(() {
      _selectedIndex = index;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('中文文本处理平台'),
      ),
      drawer: Drawer(
        // 侧边抽屉菜单
        child: ListView(
          padding: EdgeInsets.zero,
          children: [
            const DrawerHeader(
              decoration: BoxDecoration(
                color: Color(0xFF8B0000),
              ),
              child: Text(
                '功能导航',
                style: TextStyle(
                  color: Colors.white,
                  fontSize: 24,
                ),
              ),
            ),
            ListTile(
              title: const Text('首页'),
              selected: _selectedIndex == 0,
              onTap: () {
                Navigator.pop(context);
                _onItemTapped(0);
              },
            ),
            // 其他菜单项...
          ],
        ),
      ),
      body: IndexedStack(
        index: _selectedIndex,
        children: _pages,
      ),
      bottomNavigationBar: BottomNavigationBar(
        // 底部导航栏
        items: const <BottomNavigationBarItem>[
          BottomNavigationBarItem(
            icon: Icon(Icons.home),
            label: '首页',
          ),
          // 其他导航项...
        ],
        currentIndex: _selectedIndex,
        selectedItemColor: const Color(0xFF8B0000),
        onTap: _onItemTapped,
      ),
    );
  }
}
```

### 3.3 自动分词页面 (auto_segment_screen.dart)
自动分词页面实现了三种分词算法的选择和结果显示：

```dart
class AutoSegmentScreen extends StatefulWidget {
  const AutoSegmentScreen({super.key});

  @override
  State<AutoSegmentScreen> createState() => _AutoSegmentScreenState();
}

class _AutoSegmentScreenState extends State<AutoSegmentScreen> {
  String _selectedMethod = 'rule';  // 默认选择基于规则的分词
  final TextEditingController _textController = TextEditingController();
  List<String> _segmentResult = [];
  bool _isLoading = false;

  // 执行分词
  Future<void> _performSegmentation() async {
    if (_textController.text.trim().isEmpty) {
      // 输入验证
      return;
    }

    setState(() => _isLoading = true);

    try {
      // 调用API服务执行分词
      final result = await ApiService.autoSegmentation(
        textId: DateTime.now().millisecondsSinceEpoch.toString(),
        text: _textController.text,
        method: _selectedMethod,
      );

      if (result != null && result['segments'] != null) {
        setState(() {
          _segmentResult = List<String>.from(result['segments']);
          _isLoading = false;
        });
      } else {
        // 处理分词失败情况
      }
    } catch (e) {
      // 处理异常
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      // UI构建...
      // 包含分词方法选择、文本输入框、执行按钮、结果显示等组件
    );
  }
}
```

### 3.4 手动标注页面 (manual_annotation_screen.dart)
手动标注页面支持文本选择和标签添加功能：

```dart
class ManualAnnotationScreen extends StatefulWidget {
  final List<String>? autoSegmentResult;  // 可选的自动分词结果
  
  const ManualAnnotationScreen({super.key, this.autoSegmentResult});

  @override
  State<ManualAnnotationScreen> createState() => _ManualAnnotationScreenState();
}

class _ManualAnnotationScreenState extends State<ManualAnnotationScreen> {
  final TextEditingController _textController = TextEditingController();
  List<Map<String, dynamic>> _annotations = [];  // 标注结果列表
  int _selectedStart = -1;  // 选择起始位置
  int _selectedEnd = -1;    // 选择结束位置
  String _customTag = '';   // 自定义标签

  @override
  void initState() {
    super.initState();
    // 初始化文本控制器监听器
    _textController.addListener(_handleTextSelection);
  }

  // 处理文本选择变化
  void _handleTextSelection() {
    final textSelection = _textController.selection;
    if (textSelection.isValid && textSelection.start != textSelection.end) {
      if (_selectedStart != textSelection.start || _selectedEnd != textSelection.end) {
        setState(() {
          _selectedStart = textSelection.start;
          _selectedEnd = textSelection.end;
        });
      }
    } else {
      if (_selectedStart != -1 || _selectedEnd != -1) {
        setState(() {
          _selectedStart = -1;
          _selectedEnd = -1;
        });
      }
    }
  }

  // 添加标注
  void _addAnnotation(String type, String tag) {
    if (_selectedStart >= 0 && _selectedEnd > _selectedStart) {
      setState(() {
        _annotations.add({
          'start': _selectedStart,
          'end': _selectedEnd,
          'content': _textController.text.substring(_selectedStart, _selectedEnd),
          'type': type,
          'tag': tag,
        });
        // 清除选择状态
        _selectedStart = -1;
        _selectedEnd = -1;
        _textController.selection = const TextSelection.collapsed(offset: -1);
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      // UI构建...
      // 包含文本显示区域、标签按钮、标注结果显示等组件
    );
  }
}
```

### 3.5 API服务 (api_service.dart)
API服务封装了所有与后端的HTTP通信：

```dart
class ApiService {
  static final String _baseUrl = EnvironmentConfig.apiBaseUrl;

  // 自动分词接口
  static Future<Map<String, dynamic>?> autoSegmentation({
    required String textId,
    required String text,
    String method = 'jieba',
  }) async {
    try {
      // 根据前端选项映射到后端API支持的方法
      String methodToSend = method;
      if (method == 'rule') {
        methodToSend = 'rule_based';
      } else if (method == 'model') {
        methodToSend = 'model';
      }

      final response = await http.post(
        Uri.parse('$_baseUrl/segmentation/auto/$textId?method=$methodToSend'),
        headers: {'Content-Type': 'text/plain'},
        body: text,
      );

      if (response.statusCode == 200) {
        return jsonDecode(response.body) as Map<String, dynamic>;
      } else {
        // 错误处理
        return null;
      }
    } catch (e) {
      // 异常处理
      return null;
    }
  }
}
```

## 4. 核心功能实现

### 4.1 自动分词功能
自动分词功能支持三种不同的分词算法：
1. **基于规则的分词**: 使用预定义规则进行分词
2. **基于jieba的分词**: 利用jieba分词库进行分词
3. **基于大模型的智能分词**: 使用大语言模型进行智能分词

用户可以通过单选按钮选择分词方法，输入待分词文本后点击"执行分词"按钮获取分词结果。分词结果以两种形式展示：
- 用"|"符号连接的完整结果
- 以Chip组件展示的词语列表

### 4.2 手动标注功能
手动标注功能允许用户对文本进行精细化标注：
1. **文本选择**: 用户可以在文本框中通过点击拖拽选择需要标注的文本片段
2. **标签添加**: 提供预定义标签(词性标注、命名实体识别)和自定义标签功能
3. **标注管理**: 支持查看和删除已添加的标注
4. **结果导出**: 可将标注结果导出为JSON格式文件

### 4.3 UI/UX设计
前端界面遵循以下设计原则：
- **色彩搭配**: 采用暗红色(#8B0000)和墨绿色(#006400)为主色调，营造专业感
- **响应式布局**: 适配不同屏幕尺寸的设备
- **直观操作**: 通过明确的按钮和标签引导用户操作
- **实时反馈**: 在加载和操作过程中提供视觉反馈

## 5. 性能优化与错误处理

### 5.1 性能优化
- 使用const构造函数减少不必要的重建
- 合理使用Future和async/await避免阻塞UI线程
- 对大型列表使用ListView.builder按需构建

### 5.2 错误处理
- 网络请求添加try-catch异常捕获
- 对API返回状态码进行检查
- 在UI上显示友好的错误提示信息

## 6. 总结

本前端实现充分利用了Flutter框架的优势，构建了一个功能完善、界面美观的中文文本处理平台。通过合理的架构设计和组件划分，保证了代码的可维护性和扩展性。在用户体验方面，注重细节设计，提供了流畅的操作流程和清晰的视觉反馈。