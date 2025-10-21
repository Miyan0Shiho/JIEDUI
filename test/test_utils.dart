// iAnctChinese Flutter测试工具类
// 提供通用的测试辅助函数
import 'package:flutter_test/flutter_test.dart';

/// 等待异步操作完成
Future<void> waitForAsyncOperations(WidgetTester tester) async {
  await Future.delayed(const Duration(milliseconds: 100));
  await tester.pumpAndSettle();
}

/// 模拟网络响应
void mockNetworkResponse(String response) {
  // 这里可以添加网络响应模拟逻辑
}

/// 验证文本显示
void expectTextDisplayed(WidgetTester tester, String text) {
  expect(find.text(text), findsOneWidget);
}

/// 验证Widget存在
void expectWidgetExists(WidgetTester tester, Finder finder) {
  expect(finder, findsOneWidget);
}

/// 验证Widget不存在
void expectWidgetNotExists(WidgetTester tester, Finder finder) {
  expect(finder, findsNothing);
}
