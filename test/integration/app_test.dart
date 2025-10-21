// iAnctChinese Flutter应用集成测试

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:ianctchinese/main.dart' as app;
import 'package:integration_test/integration_test.dart';

void main() {
  IntegrationTestWidgetsFlutterBinding.ensureInitialized();

  group('应用集成测试', () {
    testWidgets('应用启动和基本导航测试', (tester) async {
      // 启动应用
      app.main();
      await tester.pumpAndSettle();

      // 验证应用启动成功
      expect(find.text('iAnctChinese 古汉语大模型自动标注平台'), findsOneWidget);

      // 验证主界面元素存在
      expect(find.byType(AppBar), findsOneWidget);

      // 添加更多集成测试逻辑...
    });

    testWidgets('分词功能完整流程测试', (tester) async {
      // 启动应用
      app.main();
      await tester.pumpAndSettle();

      // 打开抽屉菜单
      final drawerButton = find.byIcon(Icons.menu);
      await tester.tap(drawerButton);
      await tester.pumpAndSettle();

      // 点击自动分词导航项
      await tester.tap(find.text('自动分词'));
      await tester.pumpAndSettle();

      // 验证导航到自动分词界面
      expect(find.text('自动分词'), findsOneWidget);

      // 输入测试文本
      await tester.enterText(find.byType(TextField), '学而时习之');

      // 点击执行分词按钮
      await tester.tap(find.widgetWithText(ElevatedButton, '执行分词'));
      await tester.pumpAndSettle();

      // 验证分词结果显示
      expect(find.text('分词结果将显示在这里'), findsNothing);
    });
  });
}
