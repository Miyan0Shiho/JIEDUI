/// 知识图谱节点数据模型
class KGNode {
  final String id;
  final String name;
  final String label;
  final Map<String, dynamic> properties;
  final DateTime createdAt;
  final DateTime updatedAt;

  KGNode({
    required this.id,
    required this.name,
    required this.label,
    required this.properties,
    required this.createdAt,
    required this.updatedAt,
  });

  factory KGNode.fromJson(Map<String, dynamic> json) {
    return KGNode(
      id: json['id'] as String,
      name: json['name'] as String,
      label: json['label'] as String,
      properties: json['properties'] as Map<String, dynamic>? ?? {},
      createdAt: DateTime.parse(json['created_at'] as String),
      updatedAt: DateTime.parse(json['updated_at'] as String),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'name': name,
      'label': label,
      'properties': properties,
      'created_at': createdAt.toIso8601String(),
      'updated_at': updatedAt.toIso8601String(),
    };
  }

  /// 用于创建节点的JSON序列化方法，只包含必要字段
  Map<String, dynamic> toJsonForCreate() {
    return {
      'name': name,
      'label': label,
      'properties': properties,
    };
  }
}

/// 知识图谱关系数据模型
class KGRelationship {
  final String id;
  final String sourceNodeId;
  final String targetNodeId;
  final String relationType;
  final Map<String, dynamic> properties;
  final DateTime createdAt;

  KGRelationship({
    required this.id,
    required this.sourceNodeId,
    required this.targetNodeId,
    required this.relationType,
    required this.properties,
    required this.createdAt,
  });

  factory KGRelationship.fromJson(Map<String, dynamic> json) {
    return KGRelationship(
      id: json['id'] as String,
      sourceNodeId: json['source_node_id'] as String,
      targetNodeId: json['target_node_id'] as String,
      relationType: json['relation_type'] as String,
      properties: json['properties'] as Map<String, dynamic>? ?? {},
      createdAt: DateTime.parse(json['created_at'] as String),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'source_node_id': sourceNodeId,
      'target_node_id': targetNodeId,
      'relation_type': relationType,
      'properties': properties,
      'created_at': createdAt.toIso8601String(),
    };
  }
}

/// 知识图谱子图数据模型
class KGSubgraph {
  final List<KGNode> nodes;
  final List<KGRelationship> relationships;

  KGSubgraph({
    required this.nodes,
    required this.relationships,
  });

  factory KGSubgraph.fromJson(Map<String, dynamic> json) {
    final List<dynamic> nodesJson = json['nodes'] as List<dynamic>;
    final List<dynamic> relationshipsJson = json['relationships'] as List<dynamic>;
    
    return KGSubgraph(
      nodes: nodesJson.map((nodeJson) => KGNode.fromJson(nodeJson as Map<String, dynamic>)).toList(),
      relationships: relationshipsJson.map((relJson) => KGRelationship.fromJson(relJson as Map<String, dynamic>)).toList(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'nodes': nodes.map((node) => node.toJson()).toList(),
      'relationships': relationships.map((rel) => rel.toJson()).toList(),
    };
  }
}