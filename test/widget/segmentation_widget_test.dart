// iAnctChinese Flutter分词界面widget测试
// 2025-1-15 23:12:41 [Trae] 创建分词界面widget测试文件

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:ianctchinese/main.dart';
import 'package:ianctchinese/screens/auto_segment_screen.dart';

void main() {
  testWidgets('分词界面应该正确显示', (WidgetTester tester) async {
    // 构建分词界面
    await tester.pumpWidget(
      const MaterialApp(
        home: AutoSegmentScreen(),
      ),
    );

    // 验证界面元素存在
    expect(find.text('自动分词'), findsOneWidget);
    expect(find.byType(TextField), findsOneWidget);
    expect(find.widgetWithText(ElevatedButton, '执行分词'), findsOneWidget);
    expect(find.text('基于规则的分词'), findsOneWidget);
    expect(find.text('基于 jieba 的分词'), findsOneWidget);
    expect(find.text('基于大模型的智能分词'), findsOneWidget);
  });

  testWidgets('分词按钮点击应该触发分词操作', (WidgetTester tester) async {
    // 构建分词界面
    await tester.pumpWidget(
      const MaterialApp(
        home: AutoSegmentScreen(),
      ),
    );

    // 输入测试文本
    await tester.enterText(find.byType(TextField), '学而时习之');

    // 选择基于规则的分词方法
    await tester.tap(find.text('基于规则的分词'));
    await tester.pumpAndSettle();

    // 点击分词按钮
    await tester.tap(find.widgetWithText(ElevatedButton, '执行分词'));
    
    // 等待界面更新
    await tester.pumpAndSettle();

    // 验证分词结果显示
    expect(find.text('分词结果将显示在这里'), findsNothing);
  });
}