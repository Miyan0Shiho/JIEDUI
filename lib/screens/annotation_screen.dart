// 标注界面，支持手动标注和AI自动标注功能
// 实现了文本选择、标签添加、自动标注和结果导出功能

import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:path_provider/path_provider.dart';

// 导入API服务
import '../services/api_service.dart';
// 导入知识图谱模型
import '../models/knowledge_graph_model.dart';
// 导入知识图谱界面
import 'knowledge_graph_screen.dart';
// 导入文本模型
import '../models/text_model.dart';

class AnnotationScreen extends StatefulWidget {
  // 添加一个构造函数参数，用于接收文本ID、内容和自动分词结果
  const AnnotationScreen({super.key, this.textId, this.textContent, this.autoSegmentResult});

  final String? textId;
  final String? textContent;
  final List<String>? autoSegmentResult;

  @override
  State<AnnotationScreen> createState() => _AnnotationScreenState();
}

class _AnnotationScreenState extends State<AnnotationScreen> {
  final TextEditingController _textController = TextEditingController();
  final List<Map<String, dynamic>> _annotations = [];
  final List<Map<String, dynamic>> _autoAnnotations = [];
  int _selectedStart = -1;
  int _selectedEnd = -1;
  String _customTag = '';
  bool _isLoading = false;
  bool _showAutoAnnotations = false;

  @override
  void initState() {
    super.initState();
    // 如果有传入文本内容，则初始化文本
    if (widget.textContent != null && widget.textContent!.isNotEmpty) {
      _textController.text = widget.textContent!;
    }
    // 如果有传入自动分词结果，则初始化文本
    else if (widget.autoSegmentResult != null && widget.autoSegmentResult!.isNotEmpty) {
      _textController.text = widget.autoSegmentResult!.join('');
    }

    // 添加监听器来监听文本选择的变化
    _textController.addListener(_handleTextSelection);
  }

  @override
  void dispose() {
    _textController
      ..removeListener(_handleTextSelection)
      ..dispose();
    super.dispose();
  }

  void _handleTextSelection() {
    // 获取TextField的文本选择范围
    final textSelection = _textController.selection;
    if (textSelection.isValid && textSelection.start != textSelection.end) {
      // 只有当选择发生变化时才更新状态
      if (_selectedStart != textSelection.start ||
          _selectedEnd != textSelection.end) {
        setState(() {
          _selectedStart = textSelection.start;
          _selectedEnd = textSelection.end;
        });
      }
    } else {
      // 如果没有选择文本，重置选择状态
      if (_selectedStart != -1 || _selectedEnd != -1) {
        setState(() {
          _selectedStart = -1;
          _selectedEnd = -1;
        });
      }
    }
  }

  void _addAnnotation(String type, String tag) {
    if (_selectedStart >= 0 && _selectedEnd > _selectedStart) {
      setState(() {
        _annotations.add({
          'start': _selectedStart,
          'end': _selectedEnd,
          'content':
              _textController.text.substring(_selectedStart, _selectedEnd),
          'type': type,
          'tag': tag,
        });
        // 添加标注后清除选择状态
        _selectedStart = -1;
        _selectedEnd = -1;
        // 清除文本选择
        _textController.selection = const TextSelection.collapsed(offset: -1);
      });
    }
  }

  void _addCustomAnnotation() {
    if (_selectedStart >= 0 &&
        _selectedEnd > _selectedStart &&
        _customTag.isNotEmpty) {
      setState(() {
        _annotations.add({
          'start': _selectedStart,
          'end': _selectedEnd,
          'content':
              _textController.text.substring(_selectedStart, _selectedEnd),
          'type': 'Custom',
          'tag': _customTag,
        });
        // 添加标注后清除选择状态
        _selectedStart = -1;
        _selectedEnd = -1;
        _customTag = '';
        // 清除文本选择
        _textController.selection = const TextSelection.collapsed(offset: -1);
      });
    }
  }

  Future<void> _performAutoAnnotation() async {
    if (_textController.text.trim().isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('请输入要标注的文本')),
      );
      return;
    }

    setState(() {
      _isLoading = true;
      _showAutoAnnotations = false;
    });

    try {
      // 调用API执行自动标注
      final textId = widget.textId ?? DateTime.now().millisecondsSinceEpoch.toString();
      final annotations = await ApiService.performAutoAnnotation(
        textId,
        _textController.text,
      );

      setState(() {
        _autoAnnotations.clear();
        _autoAnnotations.addAll(annotations);
        _isLoading = false;
        _showAutoAnnotations = true;
      });

      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('自动标注完成')),
      );

      // 不再自动跳转到知识图谱页面，用户可以手动点击"导入知识图谱"按钮
    } catch (e) {
      setState(() {
        _isLoading = false;
      });
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('自动标注失败: $e')),
      );
    }
  }

  void _acceptAutoAnnotations() {
    setState(() {
      _annotations.addAll(_autoAnnotations);
      _showAutoAnnotations = false;
    });
  }

  Future<void> _importToKnowledgeGraph() async {
    if (_annotations.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('没有标注结果可导入')),
      );
      return;
    }

    try {
      // 显示加载状态
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('正在清除旧知识图谱数据...')),
      );

      // 清除之前的知识图谱数据
      bool clearSuccess = await ApiService.clearAllKnowledgeGraphData();
      if (!clearSuccess) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(content: Text('清除旧知识图谱数据失败')),
        );
        return;
      }

      // 显示导入状态
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('正在导入到知识图谱...')),
      );

      // 导入每个标注项到知识图谱
      int successCount = 0;
      for (final annotation in _annotations) {
        final node = KGNode(
          id: '',
          name: annotation['content'],
          label: annotation['type'] == 'NER' ? annotation['tag'] : 'Term',
          properties: {
            'type': annotation['type'],
            'tag': annotation['tag'],
            'start': annotation['start'],
            'end': annotation['end'],
          },
          createdAt: DateTime.now(),
          updatedAt: DateTime.now(),
        );

        final createdNode = await ApiService.createNode(node);
        if (createdNode != null) {
          successCount++;
        }
      }

      // 显示导入结果
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('成功导入 $successCount/${_annotations.length} 个标注到知识图谱')),
      );

      // 导航到知识图谱页面
      Navigator.push(
        context,
        MaterialPageRoute(builder: (context) => const KnowledgeGraphScreen()),
      );
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('导入知识图谱时发生错误: $e')),
      );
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
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(content: Text('没有标注结果可导出')),
        );
      }
      return;
    }

    try {
      // 添加调试信息，显示当前API基础URL
      debugPrint('当前API基础URL: ${ApiService.baseUrl}');

      // 构建导出数据
      final exportData = {
        'text': _textController.text,
        'annotations': _annotations,
        'exportTime': DateTime.now().toIso8601String(),
      };

      // 将数据转换为JSON字符串
      final jsonString = const JsonEncoder.withIndent('  ').convert(exportData);

      // 获取文档目录
      final directory = await getApplicationDocumentsDirectory();
      final filePath =
          '${directory.path}/annotations_${DateTime.now().millisecondsSinceEpoch}.json';

      // 写入文件
      final file = File(filePath);
      await file.writeAsString(jsonString);

      // 显示成功消息
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('标注结果已导出到: $filePath')),
        );
      }
    } catch (e, stackTrace) {
      // 添加更详细的错误信息
      debugPrint('导出过程中发生错误: $e\nStack trace: $stackTrace');
      // 显示错误消息
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('导出失败: $e')),
        );
      }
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
              '文本标注',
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
                    letterSpacing: 1,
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
            // 使用TextField显示文本，支持文本选择
            TextField(
              controller: _textController,
              maxLines: 8,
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
            if (_selectedStart >= 0 && _selectedEnd > _selectedStart)
              Container(
                padding: const EdgeInsets.all(8),
                decoration: BoxDecoration(
                  color: Colors.blue.withValues(alpha: 0.1),
                  borderRadius: BorderRadius.circular(4),
                  border: Border.all(color: Colors.blue),
                ),
                child: Text(
                  '已选择: "${_textController.text.substring(_selectedStart, _selectedEnd)}" '
                  '(${_selectedEnd - _selectedStart} 个字符)',
                  style: const TextStyle(
                    color: Colors.blue,
                    fontWeight: FontWeight.bold,
                  ),
                ),
              ),
            const SizedBox(height: 10),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceEvenly,
              children: [
                ElevatedButton(
                  onPressed: _performAutoAnnotation,
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF006400), // 墨绿色背景
                  ),
                  child: _isLoading
                      ? const SizedBox(
                          width: 20,
                          height: 20,
                          child: CircularProgressIndicator(
                            strokeWidth: 2,
                            valueColor: AlwaysStoppedAnimation<Color>(Colors.white),
                          ),
                        )
                      : const Text('AI自动标注'),
                ),
                ElevatedButton(
                  onPressed: _showAutoAnnotations ? _acceptAutoAnnotations : null,
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF4682B4), // 钢蓝色背景
                  ),
                  child: const Text('接受自动标注'),
                ),
              ],
            ),
            const SizedBox(height: 10),
            const Text(
              '预定义标签：',
              style: TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
                height: 1.3,
                letterSpacing: 1,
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
                  onPressed: () => _addAnnotation('POS', '副词'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF8B0000), // 暗红色背景
                  ),
                  child: const Text('副词'),
                ),
                ElevatedButton(
                  onPressed: () => _addAnnotation('POS', '数词'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF8B0000), // 暗红色背景
                  ),
                  child: const Text('数词'),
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
                ElevatedButton(
                  onPressed: () => _addAnnotation('NER', '官职'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF006400), // 墨绿色背景
                  ),
                  child: const Text('官职'),
                ),
                ElevatedButton(
                  onPressed: () => _addAnnotation('NER', '典籍'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF006400), // 墨绿色背景
                  ),
                  child: const Text('典籍'),
                ),
                ElevatedButton(
                  onPressed: () => _addAnnotation('NER', '事件'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF006400), // 墨绿色背景
                  ),
                  child: const Text('事件'),
                ),
                ElevatedButton(
                  onPressed: () => _addAnnotation('NER', '亲属关系'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF006400), // 墨绿色背景
                  ),
                  child: const Text('亲属关系'),
                ),
                ElevatedButton(
                  onPressed: () => _addAnnotation('NER', '子嗣关系'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF006400), // 墨绿色背景
                  ),
                  child: const Text('子嗣关系'),
                ),
                ElevatedButton(
                  onPressed: () => _addAnnotation('NER', '任职关系'),
                  style: ElevatedButton.styleFrom(
                    backgroundColor: const Color(0xFF006400), // 墨绿色背景
                  ),
                  child: const Text('任职关系'),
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
                letterSpacing: 1,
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
            if (_showAutoAnnotations && _autoAnnotations.isNotEmpty) ...[
              const Text(
                '自动标注结果：',
                style: TextStyle(
                  fontSize: 18,
                  fontWeight: FontWeight.bold,
                  height: 1.3,
                  letterSpacing: 1,
                  color: Color(0xFF333333),
                ),
              ),
              const SizedBox(height: 10),
              Container(
                height: 150,
                decoration: BoxDecoration(
                  border: Border.all(color: const Color(0xFFE0E0E0)),
                  borderRadius: BorderRadius.circular(5),
                  color: Colors.white,
                ),
                child: ListView.builder(
                  itemCount: _autoAnnotations.length,
                  itemBuilder: (context, index) {
                    final annotation = _autoAnnotations[index];
                    return Card(
                      margin: const EdgeInsets.symmetric(
                        horizontal: 10,
                        vertical: 5,
                      ),
                      elevation: 2,
                      color: const Color(0xFFFFF8DC), // 玉米色卡片背景
                      child: ListTile(
                        title: Text('${annotation['content']}'),
                        subtitle: Text(
                          '${annotation['type']}: ${annotation['tag']}',
                        ),
                      ),
                    );
                  },
                ),
              ),
              const SizedBox(height: 10),
            ],
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                const Text(
                  '标注结果：',
                  style: TextStyle(
                    fontSize: 18,
                    fontWeight: FontWeight.bold,
                    height: 1.3,
                    letterSpacing: 1,
                    color: Color(0xFF333333),
                  ),
                ),
                Row(
                  children: [
                    Text(
                      '总计: ${_annotations.length} 个',
                      style: const TextStyle(
                        fontSize: 16,
                        color: Color(0xFF666666),
                      ),
                    ),
                    const SizedBox(width: 10),
                    ElevatedButton(
                      onPressed: _importToKnowledgeGraph,
                      style: ElevatedButton.styleFrom(
                        backgroundColor: const Color(0xFF006400), // 墨绿色背景
                      ),
                      child: const Text('导入知识图谱'),
                    ),
                  ],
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
                            horizontal: 10,
                            vertical: 5,
                          ),
                          elevation: 2,
                          color: const Color(0xFFFFF8DC), // 玉米色卡片背景
                          child: ListTile(
                            title: Text('${annotation['content']}'),
                            subtitle: Text(
                              '${annotation['type']}: ${annotation['tag']}',
                            ),
                            trailing: IconButton(
                              icon: const Icon(
                                Icons.delete,
                                color: Color(0xFFFF4500),
                              ),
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
              '• AI自动标注：使用AI模型自动识别实体和词性\n'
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