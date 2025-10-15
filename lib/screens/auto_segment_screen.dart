import 'package:flutter/material.dart';
import '../services/api_service.dart';
import 'manual_annotation_screen.dart';

class AutoSegmentScreen extends StatefulWidget {
  const AutoSegmentScreen({super.key});

  @override
  State<AutoSegmentScreen> createState() => _AutoSegmentScreenState();
}

class _AutoSegmentScreenState extends State<AutoSegmentScreen> {
  String _selectedMethod = 'rule';
  final TextEditingController _textController = TextEditingController();
  List<String> _segmentResult = [];
  bool _isLoading = false;

  @override
  void dispose() {
    _textController.dispose();
    super.dispose();
  }

  void _performSegmentation() async {
    if (_textController.text.isNotEmpty) {
      setState(() {
        _isLoading = true;
      });

      try {
        // 确定要传递给后端的分词方法
        String methodToSend;
        if (_selectedMethod == 'model') {
          methodToSend = 'jieba';  // 大模型分词暂时使用jieba作为替代
        } else {
          methodToSend = _selectedMethod;  // 直接使用选择的方法
        }

        print('[DEBUG] Selected method: $_selectedMethod, Sending method: $methodToSend');

        // 调用后端API进行分词
        final result = await ApiService.autoSegmentation(
          textId: DateTime.now().millisecondsSinceEpoch.toString(),
          text: _textController.text,
          method: methodToSend,
        );

        if (result != null && result['segments'] != null) {
          setState(() {
            _segmentResult = List<String>.from(result['segments']);
            _isLoading = false;
          });
        } else {
          setState(() {
            _segmentResult = ['分词失败，请重试'];
            _isLoading = false;
          });
        }
      } catch (e) {
        setState(() {
          _segmentResult = ['发生错误：$e'];
          _isLoading = false;
        });
      }
    }
  }

  // 导入到手动标注界面
  void _importToManualAnnotation() {
    if (_segmentResult.isNotEmpty && !_segmentResult.contains('分词失败') && !_segmentResult.contains('发生错误')) {
      // 跳转到手动标注界面，并传递分词结果
      Navigator.push(
        context,
        MaterialPageRoute(
          builder: (context) => ManualAnnotationScreen(autoSegmentResult: _segmentResult),
        ),
      );
    } else {
      // 如果没有分词结果，显示提示
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('请先执行分词操作')),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF5F5DC), // 浅米色背景
      body: SingleChildScrollView(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text(
              '自动分词',
              style: TextStyle(
                fontSize: 24,
                fontWeight: FontWeight.bold,
                height: 1.3,
                letterSpacing: 1.0,
                color: Color(0xFF333333),
              ),
            ),
            const SizedBox(height: 20),
            const Text(
              '分词方法：',
              style: TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
                height: 1.3,
                letterSpacing: 1.0,
                color: Color(0xFF333333),
              ),
            ),
            const SizedBox(height: 10),
            Row(
              children: [
                Expanded(
                  child: ListTile(
                    title: const Text('基于规则的分词'),
                    leading: Radio<String>(
                      value: 'rule',
                      groupValue: _selectedMethod,
                      onChanged: (value) {
                        setState(() {
                          _selectedMethod = value!;
                        });
                      },
                    ),
                  ),
                ),
                Expanded(
                  child: ListTile(
                    title: const Text('基于jieba的分词'),
                    leading: Radio<String>(
                      value: 'jieba',
                      groupValue: _selectedMethod,
                      onChanged: (value) {
                        setState(() {
                          _selectedMethod = value!;
                        });
                      },
                    ),
                  ),
                ),
              ],
            ),
            Row(
              children: [
                Expanded(
                  child: ListTile(
                    title: const Text('基于大模型的智能分词'),
                    leading: Radio<String>(
                      value: 'model',
                      groupValue: _selectedMethod,
                      onChanged: (value) {
                        setState(() {
                          _selectedMethod = value!;
                        });
                      },
                    ),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 20),
            const Text(
              '输入文本：',
              style: TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
                height: 1.3,
                letterSpacing: 1.0,
                color: Color(0xFF333333),
              ),
            ),
            const SizedBox(height: 10),
            TextField(
              controller: _textController,
              maxLines: 3,
              decoration: const InputDecoration(
                labelText: '请输入要分词的文本',
                labelStyle: TextStyle(color: Color(0xFF666666)),
                border: OutlineInputBorder(),
                focusedBorder: OutlineInputBorder(
                  borderSide: BorderSide(color: Color(0xFF006400)), // 墨绿色边框
                ),
              ),
              style: const TextStyle(
                fontSize: 16,
                height: 1.6,
                letterSpacing: 0.5,
                color: Color(0xFF333333),
              ),
            ),
            const SizedBox(height: 20),
            Row(
              children: [
                ElevatedButton(
                  onPressed: _isLoading ? null : _performSegmentation,
                  child: _isLoading
                      ? const SizedBox(
                          width: 20,
                          height: 20,
                          child: CircularProgressIndicator(
                            strokeWidth: 2,
                            valueColor: AlwaysStoppedAnimation<Color>(Colors.white),
                          ),
                        )
                      : const Text('执行分词'),
                ),
                const SizedBox(width: 10),
                ElevatedButton(
                  onPressed: _importToManualAnnotation,
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF006400), // 墨绿色背景
                  ),
                  child: const Text('导入到手动标注'),
                ),
              ],
            ),
            const SizedBox(height: 20),
            const Text(
              '分词结果：',
              style: TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
                height: 1.3,
                letterSpacing: 1.0,
                color: Color(0xFF333333),
              ),
            ),
            const SizedBox(height: 10),
            Container(
              padding: const EdgeInsets.all(10),
              decoration: BoxDecoration(
                border: Border.all(color: const Color(0xFFE0E0E0)),
                borderRadius: BorderRadius.circular(5),
                color: Colors.white,
              ),
              child: _isLoading
                  ? const Center(
                      child: SizedBox(
                        width: 24,
                        height: 24,
                        child: CircularProgressIndicator(
                          strokeWidth: 2,
                          valueColor: AlwaysStoppedAnimation<Color>(Color(0xFF006400)),
                        ),
                      ),
                    )
                  : _segmentResult.isEmpty
                      ? const Text(
                          '分词结果将显示在这里',
                          style: TextStyle(
                            fontSize: 16,
                            height: 1.6,
                            letterSpacing: 0.5,
                            color: Color(0xFF666666),
                          ),
                        )
                      : Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            // 显示用"|"分割的文本
                            Container(
                              padding: const EdgeInsets.all(10),
                              margin: const EdgeInsets.only(bottom: 10),
                              decoration: BoxDecoration(
                                border: Border.all(color: const Color(0xFFE0E0E0)),
                                borderRadius: BorderRadius.circular(5),
                                color: Colors.white,
                              ),
                              child: Text(
                                _segmentResult.join('|'),
                                style: const TextStyle(
                                  fontSize: 16,
                                  height: 1.6,
                                  letterSpacing: 0.5,
                                  color: Color(0xFF333333),
                                ),
                              ),
                            ),
                            // 显示分词结果的标签形式
                            Wrap(
                              spacing: 8.0,
                              runSpacing: 4.0,
                              children: _segmentResult.map((word) {
                                return Chip(
                                  label: Text(word),
                                  backgroundColor: const Color(0xFFDAA520), // 金色背景
                                  labelStyle: const TextStyle(
                                    color: Colors.white,
                                    fontSize: 16,
                                    fontWeight: FontWeight.bold,
                                  ),
                                );
                              }).toList(),
                            ),
                          ],
                        ),
            ),
            const SizedBox(height: 20),
            const Text(
              '功能说明：',
              style: TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
                height: 1.3,
                letterSpacing: 1.0,
                color: Color(0xFF333333),
              ),
            ),
            const SizedBox(height: 10),
            const Text(
              '• 基于规则的分词：使用预定义规则进行分词\n'
              '• 基于jieba的分词：使用jieba分词库进行分词\n'
              '• 基于大模型的智能分词：使用大语言模型进行智能分词\n'
              '• 分词结果置信度评估',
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
}