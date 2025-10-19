import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:ianctchinese/main.dart';

void main() {
  testWidgets('App launches test', (WidgetTester tester) async {
    await tester.pumpWidget(const MyApp());
    // 由于应用中有多个Scaffold（HomeScreen和_HomeContent），我们需要检查至少有一个
    expect(find.byType(Scaffold), findsWidgets);
  });
}
