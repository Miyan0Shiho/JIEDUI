/// iAnctChinese Flutter测试工具类
/// 2025-1-15 23:12:41 [Trae] 创建Flutter测试工具类

import 'package:flutter_test/flutter_test.dart';

class TestUtils {
  /// 等待异步操作完成
  static Future<void> waitForAsyncOperations() async {
    await Future.delayed(const Duration(milliseconds: 100));
    await tester.pumpAndSettle();
  }

  /// 模拟网络响应
  static void mockNetworkResponse(String response) {
    // 这里可以添加网络响应模拟逻辑
  }

  /// 验证文本显示
  static void expectTextDisplayed(WidgetTester tester, String text) {
    expect(find.text(text), findsOneWidget);
  }

  /// 验证Widget存在
  static void expectWidgetExists(WidgetTester tester, Finder finder) {
    expect(finder, findsOneWidget);
  }

  /// 验证Widget不存在
  static void expectWidgetNotExists(WidgetTester tester, Finder finder) {
    expect(finder, findsNothing);
  }
}