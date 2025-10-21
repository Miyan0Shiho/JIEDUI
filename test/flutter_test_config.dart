
import 'dart:async';

import 'package:flutter_test/flutter_test.dart';

/// 测试执行入口函数
Future<void> testExecutable(FutureOr<void> Function() testMain) async {
  // 在这里可以添加测试配置
  TestWidgetsFlutterBinding.ensureInitialized();

  // 设置测试环境变量
  setUpAll(() {
    // 可以在这里设置全局测试配置
  });

  // 运行测试
  await testMain();
}
