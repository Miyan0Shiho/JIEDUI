import 'package:flutter/material.dart';
import 'dart:convert';
import 'package:file_picker/file_picker.dart';
import 'package:path_provider/path_provider.dart';
import 'dart:io';

class ManualAnnotationScreen extends StatefulWidget {
  // 添加一个构造函数参数，用于接收自动分词结果
  final List<String>? autoSegmentResult;
  
  const ManualAnnotationScreen({super.key, this.autoSegmentResult});

  @override
  State<ManualAnnotationScreen> createState() => _ManualAnnotationScreenState();
}

class _ManualAnnotationScreenState extends State<ManualAnnotationScreen> {
  final TextEditingController _textController = TextEditingController();
  List<Map<String, dynamic>> _annotations = [];
  int _selectedStart = -1;
  int _selectedEnd = -1;
  String _customTag = '';
  String _selectedText = '';

  @override
  void initState() {
    super.initState();
    // 如果有传入自动分词结果，则初始化文本
    if (widget.autoSegmentResult != null && widget.autoSegmentResult!.isNotEmpty) {
      _initializeWithAutoSegmentResult();
    }
    
    // 添加文本选择监听器
    _textController.addListener(_onTextChanged);
  }

  // 初始化文本为自动分词结果，用多个空格分割
  void _initializeWithAutoSegmentResult() {
    // 使用多个空格分割分词结果
    final segmentedText = widget.autoSegmentResult!.join('    '); // 4个空格
    _textController.text = segmentedText;
  }

  // 文本变化监听器
  void _onTextChanged() {
    // 获取当前文本选择
    final selection = _textController.selection;
    if (selection.isValid && selection.start != selection.end) {
      // 有文本被选中
      final selectedText = _textController.text.substring(selection.start, selection.end);
      if (mounted) {  // 确保widget仍然挂载
        setState(() {
          _selectedStart = selection.start;
          _selectedEnd = selection.end;
          _selectedText = selectedText;
        });
      }
    } else {
      // 没有文本被选中
      if (mounted) {  // 确保widget仍然挂载
        setState(() {
          _selectedStart = -1;
          _selectedEnd = -1;
          _selectedText = '';
        });
      }
    }
  }

  @override
  void dispose() {
    _textController.removeListener(_onTextChanged);
    _textController.dispose();
    super.dispose();
  }

  void _addAnnotation(String type, String tag) {
    if (_selectedStart >= 0 && _selectedEnd > _selectedStart) {
      setState(() {
        _annotations.add({
          'start': _selectedStart,
          'end': _selectedEnd,
          'content': _selectedText,
          'type': type,
          'tag': tag,
        });
        // 添加标注后清除选择状态
        _selectedStart = -1;
        _selectedEnd = -1;
        _selectedText = '';
        // 清除文本选择
        _textController.selection = const TextSelection.collapsed(offset: -1);
      });
    }
  }

  void _addCustomAnnotation() {
    if (_selectedStart >= 0 && _selectedEnd > _selectedStart && _customTag.isNotEmpty) {
      setState(() {
        _annotations.add({
          'start': _selectedStart,
          'end': _selectedEnd,
          'content': _selectedText,
          'type': 'Custom',
          'tag': _customTag,
        });
        // 添加标注后清除选择状态
        _selectedStart = -1;
        _selectedEnd = -1;
        _selectedText = '';
        _customTag = '';
        // 清除文本选择
        _textController.selection = const TextSelection.collapsed(offset: -1);
      });
    }
  }

  void _removeAnnotation(int index) {
    setState(() {
      _annotations.removeAt(index);
    });
  }

  // 导出标注结果为JSON文件
  Future<void> _exportAnnotations() async {
    if (_annotations.isEmpty) {
      // 如果没有标注结果，显示提示
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('没有标注结果可导出')),
      );
      return;
    }

    try {
      // 构建导出数据
      final exportData = {
        'text': _textController.text,
        'annotations': _annotations,
        'exportTime': DateTime.now().toIso8601String(),
      };

      // 将数据转换为JSON字符串
      final jsonString = const JsonEncoder.withIndent('  ').convert(exportData);

      // 让用户选择保存位置
      final savePath = await FilePicker.platform.saveFile(
        dialogTitle: '请选择保存位置:',
        fileName: 'annotations_${DateTime.now().millisecondsSinceEpoch}.json',
        type: FileType.custom,
        allowedExtensions: ['json'],
      );

      // 如果用户取消了选择，直接返回
      if (savePath == null) {
        return;
      }

      // 写入文件
      final file = File(savePath);
      await file.writeAsString(jsonString);

      // 显示成功消息
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('标注结果已导出到: $savePath')),
      );
    } catch (e) {
      // 显示错误消息
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('导出失败: $e')),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    // 构建待标注文本的显示内容
    if (widget.autoSegmentResult != null && widget.autoSegmentResult!.isNotEmpty) {
      // 只在初始时设置文本
      if (_textController.text.isEmpty) {
        _initializeWithAutoSegmentResult();
      }
    }

    return Scaffold(
      backgroundColor: const Color(0xFFF5F5DC), // 浅米色背景
      body: SingleChildScrollView(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text(
              '手动标注',
              style: TextStyle(
                fontSize: 24,
                fontWeight: FontWeight.bold,
                height: 1.3,
                letterSpacing: 1.0,
                color: Color(0xFF333333),
              ),
            ),
            const SizedBox(height: 20),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                const Text(
                  '待标注文本：',
                  style: TextStyle(
                    fontSize: 18,
                    fontWeight: FontWeight.bold,
                    height: 1.3,
                    letterSpacing: 1.0,
                    color: Color(0xFF333333),
                  ),
                ),
                ElevatedButton(
                  onPressed: _exportAnnotations,
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF8B0000), // 暗红色背景
                  ),
                  child: const Text('导出JSON'),
                ),
              ],
            ),
            const SizedBox(height: 10),
            // 使用TextField显示自动分词结果，支持文本选择
            TextField(
              controller: _textController,
              maxLines: 5,
              // 启用文本选择
              enableInteractiveSelection: true,
              decoration: const InputDecoration(
                labelText: '请输入要标注的文本',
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
            const SizedBox(height: 10),
            // 显示当前选择的文本信息
            if (_selectedText.isNotEmpty)
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: Colors.blue.withOpacity(0.1),
                  borderRadius: BorderRadius.circular(8),
                  border: Border.all(color: Colors.blue, width: 2),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Text(
                      '当前选中的文本：',
                      style: TextStyle(
                        fontSize: 16,
                        fontWeight: FontWeight.bold,
                        color: Colors.blue,
                      ),
                    ),
                    const SizedBox(height: 5),
                    Text(
                      '[$_selectedText]',
                      style: const TextStyle(
                        fontSize: 18,
                        color: Colors.blue,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                    const SizedBox(height: 5),
                    Text(
                      '字符数: ${_selectedText.length}',
                      style: const TextStyle(
                        fontSize: 14,
                        color: Colors.blue,
                      ),
                    ),
                  ],
                ),
              ),
            const SizedBox(height: 20),
            const Text(
              '预定义标签：',
              style: TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
                height: 1.3,
                letterSpacing: 1.0,
                color: Color(0xFF333333),
              ),
            ),
            const SizedBox(height: 10),
            Wrap(
              spacing: 10,
              runSpacing: 10,
              children: [
                ElevatedButton(
                  onPressed: () => _addAnnotation('POS', '名词'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF8B0000), // 暗红色背景
                  ),
                  child: const Text('名词'),
                ),
                ElevatedButton(
                  onPressed: () => _addAnnotation('POS', '动词'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF8B0000), // 暗红色背景
                  ),
                  child: const Text('动词'),
                ),
                ElevatedButton(
                  onPressed: () => _addAnnotation('POS', '形容词'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF8B0000), // 暗红色背景
                  ),
                  child: const Text('形容词'),
                ),
                ElevatedButton(
                  onPressed: () => _addAnnotation('NER', '人物'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF006400), // 墨绿色背景
                  ),
                  child: const Text('人物'),
                ),
                ElevatedButton(
                  onPressed: () => _addAnnotation('NER', '地点'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF006400), // 墨绿色背景
                  ),
                  child: const Text('地点'),
                ),
                ElevatedButton(
                  onPressed: () => _addAnnotation('NER', '时间'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF006400), // 墨绿色背景
                  ),
                  child: const Text('时间'),
                ),
              ],
            ),
            const SizedBox(height: 20),
            const Text(
              '自定义标签：',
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
                  child: TextField(
                    decoration: const InputDecoration(
                      labelText: '输入自定义标签',
                      border: OutlineInputBorder(),
                    ),
                    onChanged: (value) => setState(() => _customTag = value),
                  ),
                ),
                const SizedBox(width: 10),
                ElevatedButton(
                  onPressed: _addCustomAnnotation,
                  child: const Text('添加'),
                ),
              ],
            ),
            const SizedBox(height: 20),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                const Text(
                  '标注结果：',
                  style: TextStyle(
                    fontSize: 18,
                    fontWeight: FontWeight.bold,
                    height: 1.3,
                    letterSpacing: 1.0,
                    color: Color(0xFF333333),
                  ),
                ),
                Text(
                  '总计: ${_annotations.length} 个',
                  style: const TextStyle(
                    fontSize: 16,
                    color: Color(0xFF666666),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 10),
            Container(
              height: 200,
              decoration: BoxDecoration(
                border: Border.all(color: const Color(0xFFE0E0E0)),
                borderRadius: BorderRadius.circular(5),
                color: Colors.white,
              ),
              child: _annotations.isEmpty
                  ? const Center(
                      child: Text(
                        '标注结果将显示在这里',
                        style: TextStyle(
                          fontSize: 16,
                          height: 1.6,
                          letterSpacing: 0.5,
                          color: Color(0xFF666666),
                        ),
                      ),
                    )
                  : ListView.builder(
                      itemCount: _annotations.length,
                      itemBuilder: (context, index) {
                        final annotation = _annotations[index];
                        return Card(
                          margin: const EdgeInsets.symmetric(
                              horizontal: 10, vertical: 5),
                          elevation: 2,
                          color: const Color(0xFFFFF8DC), // 玉米色卡片背景
                          child: ListTile(
                            title: Text('${annotation['content']}'),
                            subtitle: Text('${annotation['type']}: ${annotation['tag']}'),
                            trailing: IconButton(
                              icon: const Icon(Icons.delete, color: Color(0xFFFF4500)),
                              onPressed: () => _removeAnnotation(index),
                            ),
                          ),
                        );
                      },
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
              '• 选择文本：在文本框中点击并拖拽选择要标注的文本\n'
              '• 添加标注：选择预定义标签或输入自定义标签\n'
              '• 导出结果：将标注结果导出为JSON格式文件',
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