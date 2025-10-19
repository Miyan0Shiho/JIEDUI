# iAnctChinese Flutter测试指南

## 目录结构

```
test/
├── README.md                    # Flutter测试说明文档
├── flutter_test_config.dart     # Flutter测试配置
├── run_flutter_tests.sh         # Flutter测试运行脚本
├── test_utils.dart              # Flutter测试工具类
├── widget_test.dart             # 默认widget测试文件
├── docs/                        # 测试文档
│   └── flutter_test_guide.md    # Flutter测试指南
├── integration/                 # 集成测试
│   └── app_test.dart            # 应用集成测试
├── unit/                        # 单元测试
│   └── segmentation_test.dart   # 分词单元测试
└── widget/                      # Widget测试
    └── segmentation_widget_test.dart  # 分词Widget测试
```

## 测试类型

### 单元测试 (Unit Tests)
测试单个函数、方法或类，不涉及Flutter框架。

### Widget测试 (Widget Tests)
测试Flutter Widget的行为和外观。

### 集成测试 (Integration Tests)
测试整个应用或应用的大部分功能。

## 运行测试

### 运行所有测试

```bash
# 方法1: 使用Flutter命令
flutter test

# 方法2: 使用测试脚本
./test/run_flutter_tests.sh
```

### 运行特定类型测试

```bash
# 运行单元测试
flutter test test/unit/

# 运行Widget测试
flutter test test/widget/

# 运行集成测试
flutter test test/integration/
```

### 运行特定测试文件

```bash
# 运行特定测试文件
flutter test test/unit/segmentation_test.dart
```

## 测试工具

### TestUtils类
提供Flutter测试辅助功能：
- `waitForAsyncOperations()`: 等待异步操作完成
- `mockNetworkResponse()`: 模拟网络响应
- `expectTextDisplayed()`: 验证文本显示
- `expectWidgetExists()`: 验证Widget存在
- `expectWidgetNotExists()`: 验证Widget不存在

### 测试配置
`flutter_test_config.dart`文件用于配置测试环境。

## 测试最佳实践

1. 为不同的测试类型创建相应的目录
2. 使用清晰的测试名称描述测试目的
3. 在测试中使用适当的setUp和tearDown方法
4. 使用Finder定位Widget而不是依赖索引
5. 验证用户可见的行为而不是实现细节
6. 使用模拟对象替代真实的服务依赖
7. 保持测试的独立性和可重复性
8. 定期运行测试并检查覆盖率

## 测试标记

在测试中可以使用以下标记：
- `group()`: 测试组
- `test()`: 测试用例
- `setUp()`: 测试前准备
- `tearDown()`: 测试后清理

## 测试覆盖率

使用以下命令生成测试覆盖率报告：

```bash
# 生成覆盖率报告
flutter test --coverage

# 生成HTML格式的覆盖率报告
genhtml coverage/lcov.info -o coverage/html
```

## 常见测试场景

### 测试异步操作
```dart
test('测试异步操作', () async {
  // 执行异步操作
  await someAsyncOperation();
  
  // 等待UI更新
  await tester.pumpAndSettle();
  
  // 验证结果
  expect(find.text('完成'), findsOneWidget);
});
```

### 测试用户交互
```dart
testWidgets('测试按钮点击', (WidgetTester tester) async {
  // 构建Widget
  await tester.pumpWidget(MyApp());
  
  // 查找并点击按钮
  final button = find.byKey(Key('myButton'));
  await tester.tap(button);
  
  // 触发重绘
  await tester.pump();
  
  // 验证结果
  expect(find.text('已点击'), findsOneWidget);
});
```

### 测试表单输入
```dart
testWidgets('测试表单输入', (WidgetTester tester) async {
  // 构建Widget
  await tester.pumpWidget(MyForm());
  
  // 输入文本
  await tester.enterText(find.byType(TextField), '测试文本');
  
  // 触发重绘
  await tester.pump();
  
  // 验证输入
  expect(find.text('测试文本'), findsOneWidget);
});
```