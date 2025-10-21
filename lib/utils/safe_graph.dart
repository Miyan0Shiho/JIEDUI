// safe_graph.dart
// 实现一个安全的Graph包装类，用于避免空值检查操作符异常
// 2025-1-15 23:12:41 [Trae] 创建SafeGraph类以解决空值检查问题

import 'package:graphview/GraphView.dart';
import 'package:flutter/material.dart';

/// 安全的Graph包装类，用于避免空值检查操作符异常
class SafeGraph {
  final Graph _graph;

  SafeGraph() : _graph = Graph();

  /// 获取内部Graph对象
  Graph get graph => _graph;

  /// 安全地添加节点
  void addNode(Node node) {
    try {
      _graph.addNode(node);
    } catch (e) {
      // 忽略添加节点时的异常
      print('Warning: Failed to add node: $e');
    }
  }

  /// 安全地添加边
  void addEdge(Node source, Node destination, {Paint? paint}) {
    try {
      // 检查源节点和目标节点是否有效
      if (source.key != null && destination.key != null) {
        _graph.addEdge(source, destination, paint: paint);
      } else {
        print('Warning: Invalid source or destination node');
      }
    } catch (e) {
      // 忽略添加边时的异常
      print('Warning: Failed to add edge: $e');
    }
  }

  /// 安全地清除图形数据
  void clear() {
    try {
      _graph.nodes.clear();
      _graph.edges.clear();
    } catch (e) {
      print('Warning: Failed to clear graph: $e');
    }
  }

  /// 获取节点数量
  int get nodeCount => _graph.nodes.length;

  /// 获取边数量
  int get edgeCount => _graph.edges.length;
}