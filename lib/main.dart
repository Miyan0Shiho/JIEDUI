import 'package:flutter/material.dart';
import 'screens/home_screen.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  // This widget is the root of your application.
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'iAnctChinese 古汉语大模型自动标注平台',
      theme: ThemeData(
        // 使用浅米色作为主背景色
        scaffoldBackgroundColor: const Color(0xFFF5F5DC),
        // 设置主色调为浅米色
        primaryColor: const Color(0xFFF5F5DC),
        // 设置辅助色
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFF8B0000), // 暗红色作为种子色
          primary: const Color(0xFFF5F5DC), // 浅米色
          secondary: const Color(0xFF006400), // 墨绿色
          tertiary: const Color(0xFFDAA520), // 金色
        ),
        // 设置导航栏样式
        appBarTheme: const AppBarTheme(
          backgroundColor: Color(0xFF8B0000), // 暗红色
          foregroundColor: Colors.white,
          titleTextStyle: TextStyle(
            fontSize: 22,
            fontWeight: FontWeight.bold,
            height: 1.3,
            letterSpacing: 1.0,
            color: Colors.white,
          ),
        ),
        // 设置按钮主题
        elevatedButtonTheme: ElevatedButtonThemeData(
          style: ElevatedButton.styleFrom(
            backgroundColor: const Color(0xFF8B0000), // 暗红色背景
            foregroundColor: Colors.white, // 白色文字
            textStyle: const TextStyle(
              fontSize: 16,
              fontWeight: FontWeight.bold,
            ),
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(8.0),
            ),
          ),
        ),
        // 设置文本主题
        textTheme: const TextTheme(
          headlineLarge: TextStyle(
            fontSize: 24,
            fontWeight: FontWeight.bold,
            height: 1.3,
            letterSpacing: 1.0,
            color: Color(0xFF333333),
          ),
          headlineMedium: TextStyle(
            fontSize: 20,
            fontWeight: FontWeight.bold,
            height: 1.3,
            letterSpacing: 1.0,
            color: Color(0xFF333333),
          ),
          bodyLarge: TextStyle(
            fontSize: 16,
            height: 1.6,
            letterSpacing: 0.5,
            color: Color(0xFF333333),
          ),
          bodyMedium: TextStyle(
            fontSize: 16,
            height: 1.6,
            letterSpacing: 0.5,
            color: Color(0xFF666666),
          ),
          labelLarge: TextStyle(
            fontSize: 16,
            fontWeight: FontWeight.bold,
          ),
          bodySmall: TextStyle(
            fontSize: 14,
            color: Color(0xFF666666),
          ),
          labelSmall: TextStyle(
            fontSize: 12,
            color: Color(0xFF666666),
          ),
        ),
      ),
      home: const HomeScreen(),
    );
  }
}
