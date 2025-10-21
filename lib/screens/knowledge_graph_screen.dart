import 'package:flutter/material.dart';
import 'package:graphview/GraphView.dart';
import '../models/knowledge_graph_model.dart';
import '../services/api_service.dart';
import '../utils/safe_graph.dart';

class KnowledgeGraphScreen extends StatefulWidget {
  const KnowledgeGraphScreen({Key? key}) : super(key: key);

  @override
  State<KnowledgeGraphScreen> createState() => _KnowledgeGraphScreenState();
}

class _KnowledgeGraphScreenState extends State<KnowledgeGraphScreen> {
  // 使用SafeGraph替代原来的Graph
  late SafeGraph safeGraph;
  List<KGNode> _nodes = [];
  bool _isLoading = false;
  final TextEditingController _searchController = TextEditingController();
  final TextEditingController _nodeNameController = TextEditingController();
  final TextEditingController _nodeLabelController = TextEditingController();
  final GlobalKey<_KnowledgeGraphScreenState> _key = GlobalKey();
  late FruchtermanReingoldAlgorithm algorithm;

  @override
  void initState() {
    super.initState();
    // 初始化SafeGraph
    safeGraph = SafeGraph();
    // 初始化算法，调整参数以减小节点间距
    algorithm = FruchtermanReingoldAlgorithm(
      FruchtermanReingoldConfiguration()
        ..iterations = 1000
        ..repulsionRate = 0.05  // 减小排斥力，使节点更靠近
        ..attractionRate = 0.2  // 增加吸引力，使节点更靠近
        ..clusterPadding = 5    // 减小簇间距
    );
    _loadNodes();
  }

  Future<void> _loadNodes() async {
    setState(() {
      _isLoading = true;
    });

    try {
      final nodes = await ApiService.getNodes();
      setState(() {
        _nodes = nodes;
        _isLoading = false;
        // 更新图形数据
        _updateGraphData();
      });
    } catch (e) {
      setState(() {
        _isLoading = false;
      });
      if (context.mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('获取节点失败: $e')),
        );
      }
    }
  }

  void _updateGraphData() {
    // 使用SafeGraph安全地清除现有图形数据
    safeGraph.clear();
    
    // 安全地添加节点到图形中，并设置较小的节点尺寸
    for (var node in _nodes) {
      final graphNode = Node.Id(node.id);
      // 设置较小的节点尺寸
      graphNode.size = const Size(80, 40);
      safeGraph.addNode(graphNode);
    }
    
    // 如果有多个节点，添加一些虚拟边以避免布局问题
    if (_nodes.length > 1 && safeGraph.nodeCount == _nodes.length) {
      for (int i = 0; i < _nodes.length - 1; i++) {
        // 确保索引有效
        if (i < safeGraph.graph.nodes.length && (i + 1) < safeGraph.graph.nodes.length) {
          final sourceNode = safeGraph.graph.nodes[i];
          final targetNode = safeGraph.graph.nodes[i + 1];
          // 安全地添加边
          safeGraph.addEdge(sourceNode, targetNode);
        }
      }
    }
  }

  Future<void> _createNode() async {
    final name = _nodeNameController.text.trim();
    final label = _nodeLabelController.text.trim();
    
    if (name.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('请输入节点名称')),
      );
      return;
    }

    try {
      final node = KGNode(
        id: '',
        name: name,
        label: label.isEmpty ? 'Unknown' : label,
        properties: {},
        createdAt: DateTime.now(),
        updatedAt: DateTime.now(),
      );

      final createdNode = await ApiService.createNode(node);
      if (createdNode != null) {
        setState(() {
          _nodes.add(createdNode);
          _nodeNameController.clear();
          _nodeLabelController.clear();
          // 更新图形数据
          _updateGraphData();
        });
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(content: Text('节点创建成功')),
        );
      }
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('创建节点失败: $e')),
      );
    }
  }

  Future<void> _deleteNode(String nodeId) async {
    try {
      final success = await ApiService.deleteNode(nodeId);
      if (success) {
        setState(() {
          _nodes.removeWhere((node) => node.id == nodeId);
          // 更新图形数据
          _updateGraphData();
        });
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(content: Text('节点删除成功')),
        );
      }
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('删除节点失败: $e')),
      );
    }
  }

  Future<void> _searchNodes(String query) async {
    if (query.isEmpty) {
      _loadNodes();
      return;
    }

    setState(() {
      _isLoading = true;
    });

    try {
      final nodes = await ApiService.searchNodes(query);
      setState(() {
        _nodes = nodes;
        _isLoading = false;
        _updateGraphData();
      });
    } catch (e) {
      setState(() {
        _isLoading = false;
      });
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('搜索节点失败: $e')),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('知识图谱'),
        backgroundColor: Colors.blue,
        leading: IconButton(
          icon: const Icon(Icons.arrow_back),
          onPressed: () {
            Navigator.of(context).pop();
          },
        ),
      ),
      body: Column(
        children: [
          // 搜索和创建节点的表单
          Padding(
            padding: const EdgeInsets.all(8.0),
            child: Row(
              children: [
                Expanded(
                  child: TextField(
                    controller: _searchController,
                    decoration: const InputDecoration(
                      hintText: '搜索节点...',
                      border: OutlineInputBorder(),
                    ),
                    onSubmitted: _searchNodes,
                  ),
                ),
                IconButton(
                  icon: const Icon(Icons.search),
                  onPressed: () => _searchNodes(_searchController.text),
                ),
              ],
            ),
          ),
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 8.0),
            child: Row(
              children: [
                Expanded(
                  child: TextField(
                    controller: _nodeNameController,
                    decoration: const InputDecoration(
                      hintText: '节点名称',
                      border: OutlineInputBorder(),
                    ),
                  ),
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: TextField(
                    controller: _nodeLabelController,
                    decoration: const InputDecoration(
                      hintText: '节点标签',
                      border: OutlineInputBorder(),
                    ),
                  ),
                ),
                IconButton(
                  icon: const Icon(Icons.add),
                  onPressed: _createNode,
                ),
              ],
            ),
          ),
          // 图形显示区域
          Expanded(
            child: _isLoading
                ? const Center(child: CircularProgressIndicator())
                : _nodes.isEmpty
                    ? const Center(child: Text('暂无数据'))
                    : InteractiveViewer(
                        constrained: false,
                        boundaryMargin: EdgeInsets.all(double.infinity),
                        minScale: 0.01,
                        maxScale: 5.0,
                        child: Container(
                          // 移除固定的宽高约束，让布局自适应
                          padding: const EdgeInsets.all(20),
                          child: GraphView(
                            key: Key(safeGraph.nodeCount.toString()), // 当节点数量变化时重新构建
                            graph: safeGraph.graph,
                            algorithm: algorithm,
                            builder: (Node node) {
                              // 自定义节点的显示
                              // 查找对应的KGNode
                              final nodeId = node.key?.value?.toString();
                              final kgNode = nodeId != null && nodeId.isNotEmpty
                                ? _nodes.firstWhere(
                                    (element) => element.id == nodeId,
                                    orElse: () => KGNode(
                                      id: '',
                                      name: '未知节点',
                                      label: 'Unknown',
                                      properties: {},
                                      createdAt: DateTime.now(),
                                      updatedAt: DateTime.now(),
                                    ),
                                  )
                                : KGNode(
                                    id: '',
                                    name: '未知节点',
                                    label: 'Unknown',
                                    properties: {},
                                    createdAt: DateTime.now(),
                                    updatedAt: DateTime.now(),
                                  );
                              
                              return Container(
                                padding: const EdgeInsets.all(8), // 减小内边距
                                decoration: BoxDecoration(
                                  color: Colors.blue,
                                  borderRadius: BorderRadius.circular(4), // 减小圆角
                                  boxShadow: const [
                                    BoxShadow(color: Colors.black26, blurRadius: 2, offset: Offset(1, 1)) // 减小阴影
                                  ],
                                ),
                                child: Text(
                                  kgNode.name,
                                  style: const TextStyle(color: Colors.white, fontSize: 10), // 减小字体大小
                                ),
                              );
                            },
                          ),
                        ),
                      ),
          ),
        ],
      ),
    );
  }
}