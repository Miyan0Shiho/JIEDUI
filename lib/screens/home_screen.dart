import 'package:flutter/material.dart';
import 'auto_segment_screen.dart';
import 'manual_annotation_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  int _selectedIndex = 0;

  @override
  Widget build(BuildContext context) => Scaffold(
        appBar: AppBar(
          title: const Text('iAnctChinese 古汉语大模型自动标注平台'),
          backgroundColor: const Color(0xFF8B0000),
          foregroundColor: Colors.white,
        ),
        drawer: Drawer(
          child: Container(
            color: const Color(0xFFF5F5DC),
            child: ListView(
              padding: EdgeInsets.zero,
              children: [
                const DrawerHeader(
                  decoration: BoxDecoration(
                    color: Color(0xFF8B0000),
                  ),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    mainAxisAlignment: MainAxisAlignment.end,
                    children:  [
                      Text(
                        'iAnctChinese',
                        style: TextStyle(
                          color: Colors.white,
                          fontSize: 24,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                      SizedBox(height: 5),
                      Text(
                        '古汉语大模型自动标注平台',
                        style: TextStyle(
                          color: Colors.white70,
                          fontSize: 14,
                        ),
                      ),
                    ],
                  ),
                ),
                ListTile(
                  leading: const Icon(Icons.home, color:  Color(0xFF8B0000)),
                  title: const Text('首页'),
                  selected: _selectedIndex == 0,
                  onTap: () {
                    setState(() => _selectedIndex = 0);
                    Navigator.pop(context);
                  },
                ),
                ListTile(
                  leading:
                      const Icon(Icons.text_format, color: Color(0xFF8B0000)),
                  title: const Text('自动分词'),
                  selected: _selectedIndex == 1,
                  onTap: () {
                    setState(() => _selectedIndex = 1);
                    Navigator.pop(context);
                  },
                ),
                ListTile(
                  leading: const Icon(Icons.edit, color: Color(0xFF006400)),
                  title: const Text('手动标注'),
                  selected: _selectedIndex == 2,
                  onTap: () {
                    setState(() => _selectedIndex = 2);
                    Navigator.pop(context);
                  },
                ),
              ],
            ),
          ),
        ),
        body: IndexedStack(
          index: _selectedIndex,
          children: const [
            _HomeContent(),
            AutoSegmentScreen(),
            ManualAnnotationScreen(),
          ],
        ),
      );
}

class _HomeContent extends StatelessWidget {
  const _HomeContent();

  @override
  Widget build(BuildContext context) => const Scaffold(
        backgroundColor: Color(0xFFF5F5DC),
        body: SingleChildScrollView(
          padding: EdgeInsets.all(20),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                '欢迎使用 iAnctChinese 古汉语大模型自动标注平台',
                style: TextStyle(
                  fontSize: 24,
                  fontWeight: FontWeight.bold,
                  height: 1.3,
                  letterSpacing: 1.0,
                  color: Color(0xFF333333),
                ),
              ),
              SizedBox(height: 20),
              Text(
                '平台简介：',
                style: TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.bold,
                  height: 1.3,
                  letterSpacing: 1.0,
                  color: Color(0xFF333333),
                ),
              ),
              SizedBox(height: 10),
              Text(
                'iAnctChinese是一个基于大语言模型的古汉语自动标注平台'
                '旨在为古汉语研究者和爱好者提供便捷的文本处理工具。'
                '平台支持自动分词、词性标注、命名实体识别等功能，'
                '帮助用户快速处理古汉语文本，提高研究效率。',
                style: TextStyle(
                  fontSize: 16,
                  height: 1.6,
                  letterSpacing: 0.5,
                  color: Color(0xFF666666),
                ),
              ),
              SizedBox(height: 20),
              Text(
                '主要功能：',
                style: TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.bold,
                  height: 1.3,
                  letterSpacing: 1.0,
                  color: Color(0xFF333333),
                ),
              ),
              SizedBox(height: 10),
              Text(
                '• 自动分词：支持基于规则、jieba 和大模型的三种分词方法\n'
                '• 手动标注：提供可视化界面进行文本标注\n'
                '• 标注导出：支持将标注结果导出为 JSON 格式\n'
                '• 大模型支持：集成先进的大语言模型进行智能处理',
                style: TextStyle(
                  fontSize: 16,
                  height: 1.6,
                  letterSpacing: 0.5,
                  color: Color(0xFF666666),
                ),
              ),
            ],
          ),
        ),
      );
}
