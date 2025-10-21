"""
iAnctChinese 知识图谱服务层
"""

from typing import List, Dict, Any, Optional
from datetime import datetime
import uuid
from neo4j import GraphDatabase

from schemas.knowledge_graph import NodeCreate, Node, RelationshipCreate, Relationship
from core.config import settings


class KnowledgeGraphService:
    def __init__(self):
        """初始化知识图谱服务"""
        self.driver = GraphDatabase.driver(
            settings.NEO4J_URL,
            auth=(settings.NEO4J_USERNAME, settings.NEO4J_PASSWORD)
        )

    def close(self):
        """关闭数据库连接"""
        self.driver.close()

    def create_node(self, node: NodeCreate) -> Node:
        """
        创建知识图谱节点
        """
        with self.driver.session() as session:
            result = session.execute_write(
                self._create_node_tx, node
            )
            return Node(**result)

    @staticmethod
    def _create_node_tx(tx, node: NodeCreate):
        """创建节点的事务函数"""
        # 处理空属性的情况
        properties = node.properties if node.properties else {}
        
        node_id = str(uuid.uuid4())
        now = datetime.utcnow()
        
        # 如果属性为空，不设置properties字段
        if not properties:
            query = (
                "CREATE (n:$label {id: $id, name: $name, "
                "created_at: $created_at, updated_at: $updated_at}) "
                "RETURN n"
            ).replace("$label", node.label)
            
            result = tx.run(
                query,
                id=node_id,
                name=node.name,
                created_at=now,
                updated_at=now
            )
        else:
            # 将属性扁平化，直接作为节点属性而不是嵌套在properties字段中
            # 构建属性键值对字符串
            property_keys = ", ".join([f"{key}: ${key}" for key in properties.keys()])
            
            query = (
                f"CREATE (n:{node.label} {{id: $id, name: $name, "
                f"created_at: $created_at, updated_at: $updated_at, {property_keys}}}) "
                "RETURN n"
            )
            
            # 将属性添加到查询参数中
            params = {
                "id": node_id,
                "name": node.name,
                "created_at": now,
                "updated_at": now
            }
            
            # 将属性扁平化添加到参数中
            for key, value in properties.items():
                params[key] = value
            
            result = tx.run(query, **params)
        
        record = result.single()
        return {
            "id": node_id,
            "name": node.name,
            "label": node.label,
            "properties": properties,
            "created_at": now,
            "updated_at": now
        }

    def get_node(self, node_id: str) -> Optional[Node]:
        """
        获取指定节点信息
        """
        with self.driver.session() as session:
            result = session.execute_read(
                self._get_node_tx, node_id
            )
            return Node(**result) if result else None

    @staticmethod
    def _get_node_tx(tx, node_id: str):
        """获取节点的事务函数"""
        query = (
            "MATCH (n {id: $node_id}) "
            "RETURN n"
        )
        result = tx.run(query, node_id=node_id)
        record = result.single()
        if record:
            node = record["n"]
            # 处理日期时间字段
            created_at = node.get("created_at")
            updated_at = node.get("updated_at")
            
            # 如果日期时间字段是Neo4j的DateTime类型，需要转换为Python datetime
            if hasattr(created_at, 'to_native'):
                created_at = created_at.to_native()
            if hasattr(updated_at, 'to_native'):
                updated_at = updated_at.to_native()
            
            # 获取扁平化的属性，排除系统字段
            properties = {}
            exclude_fields = {"id", "name", "created_at", "updated_at"}
            for key, value in node.items():
                if key not in exclude_fields:
                    properties[key] = value
            
            return {
                "id": node["id"],
                "name": node["name"],
                "label": list(node.labels)[0] if node.labels else "Unknown",
                "properties": properties,
                "created_at": created_at,
                "updated_at": updated_at
            }
        return None

    def get_nodes(self, skip: int = 0, limit: int = 100, label: str = None) -> List[Node]:
        """
        获取节点列表，支持按标签过滤
        """
        with self.driver.session() as session:
            result = session.execute_read(
                self._get_nodes_tx, skip, limit, label
            )
            return [Node(**node_data) for node_data in result]

    @staticmethod
    def _get_nodes_tx(tx, skip: int, limit: int, label: str = None):
        """获取节点列表的事务函数"""
        if label:
            query = (
                f"MATCH (n:{label}) "
                "RETURN n "
                "SKIP $skip LIMIT $limit"
            )
        else:
            query = (
                "MATCH (n) "
                "RETURN n "
                "SKIP $skip LIMIT $limit"
            )
        
        result = tx.run(query, skip=skip, limit=limit)
        nodes = []
        for record in result:
            node = record["n"]
            # 处理日期时间字段
            created_at = node.get("created_at")
            updated_at = node.get("updated_at")
            
            # 如果日期时间字段是Neo4j的DateTime类型，需要转换为Python datetime
            if hasattr(created_at, 'to_native'):
                created_at = created_at.to_native()
            if hasattr(updated_at, 'to_native'):
                updated_at = updated_at.to_native()
                
            # 获取扁平化的属性，排除系统字段
            properties = {}
            exclude_fields = {"id", "name", "created_at", "updated_at"}
            for key, value in node.items():
                if key not in exclude_fields:
                    properties[key] = value
                
            nodes.append({
                "id": node["id"],
                "name": node["name"],
                "label": list(node.labels)[0] if node.labels else "Unknown",
                "properties": properties,
                "created_at": created_at,
                "updated_at": updated_at
            })
        return nodes

    def update_node(self, node_id: str, node: NodeCreate) -> Optional[Node]:
        """
        更新节点信息
        """
        with self.driver.session() as session:
            result = session.execute_write(
                self._update_node_tx, node_id, node
            )
            return Node(**result) if result else None

    @staticmethod
    def _update_node_tx(tx, node_id: str, node: NodeCreate):
        """更新节点的事务函数"""
        # 获取当前时间
        updated_time = datetime.utcnow()
        
        # 构建SET子句，将属性扁平化处理
        set_clause = "SET n.name = $name, n.updated_at = $updated_at"
        params = {
            "node_id": node_id,
            "name": node.name,
            "updated_at": updated_time
        }
        
        # 将属性扁平化添加到SET子句中
        for key, value in node.properties.items():
            set_clause += f", n.{key} = ${key}"
            params[key] = value
            
        query = (
            f"MATCH (n {{id: $node_id}}) "
            f"{set_clause} "
            "RETURN n"
        )
        
        result = tx.run(query, **params)
        
        record = result.single()
        if record:
            node = record["n"]
            # 处理日期时间字段
            created_at = node.get("created_at")
            updated_at = node.get("updated_at")
            
            # 如果日期时间字段是Neo4j的DateTime类型，需要转换为Python datetime
            if hasattr(created_at, 'to_native'):
                created_at = created_at.to_native()
            if hasattr(updated_at, 'to_native'):
                updated_at = updated_at.to_native()
            
            # 获取扁平化的属性，排除系统字段
            properties = {}
            exclude_fields = {"id", "name", "created_at", "updated_at"}
            for key, value in node.items():
                if key not in exclude_fields:
                    properties[key] = value
            
            return {
                "id": node["id"],
                "name": node["name"],
                "label": list(node.labels)[0] if node.labels else "Unknown",
                "properties": properties,
                "created_at": created_at,
                "updated_at": updated_at
            }
        return None

    def delete_node(self, node_id: str) -> bool:
        """
        删除节点
        """
        with self.driver.session() as session:
            result = session.execute_write(
                self._delete_node_tx, node_id
            )
            return result

    @staticmethod
    def _delete_node_tx(tx, node_id: str):
        """删除节点的事务函数"""
        query = (
            "MATCH (n {id: $node_id}) "
            "DELETE n"
        )
        result = tx.run(query, node_id=node_id)
        # Neo4j的summary统计中，deleted_nodes表示删除的节点数
        summary = result.consume()
        return summary.counters.nodes_deleted > 0

    def create_relationship(self, relationship: RelationshipCreate) -> Relationship:
        """
        创建节点间关系
        """
        with self.driver.session() as session:
            result = session.execute_write(
                self._create_relationship_tx, relationship
            )
            return Relationship(**result)

    @staticmethod
    def _create_relationship_tx(tx, relationship: RelationshipCreate):
        """创建关系的事务函数"""
        query = (
            "MATCH (a {id: $source_node_id}), (b {id: $target_node_id}) "
            "CREATE (a)-[r:$relation_type {id: $id, properties: $properties, created_at: $created_at}]->(b) "
            "RETURN r"
        ).replace("$relation_type", relationship.relation_type)
        
        relationship_id = str(uuid.uuid4())
        created_at = datetime.utcnow()
        
        result = tx.run(
            query,
            id=relationship_id,
            source_node_id=relationship.source_node_id,
            target_node_id=relationship.target_node_id,
            properties=relationship.properties,
            created_at=created_at
        )
        
        record = result.single()
        return {
            "id": relationship_id,
            "source_node_id": relationship.source_node_id,
            "target_node_id": relationship.target_node_id,
            "relation_type": relationship.relation_type,
            "properties": relationship.properties,
            "created_at": created_at
        }

    def get_relationship(self, relationship_id: str) -> Optional[Relationship]:
        """
        获取指定关系信息
        """
        with self.driver.session() as session:
            result = session.execute_read(
                self._get_relationship_tx, relationship_id
            )
            return Relationship(**result) if result else None

    @staticmethod
    def _get_relationship_tx(tx, relationship_id: str):
        """获取关系的事务函数"""
        query = (
            "MATCH (a)-[r {id: $relationship_id}]->(b) "
            "RETURN r"
        )
        result = tx.run(query, relationship_id=relationship_id)
        record = result.single()
        if record:
            relationship = record["r"]
            # 处理日期时间字段
            created_at = relationship.get("created_at")
            
            # 如果日期时间字段是Neo4j的DateTime类型，需要转换为Python datetime
            if hasattr(created_at, 'to_native'):
                created_at = created_at.to_native()
            
            return {
                "id": relationship["id"],
                "source_node_id": relationship["source_node_id"],
                "target_node_id": relationship["target_node_id"],
                "relation_type": relationship.type,
                "properties": dict(relationship.get("properties", {})),
                "created_at": created_at
            }
        return None

    def get_relationships(self, skip: int = 0, limit: int = 100) -> List[Relationship]:
        """
        获取关系列表
        """
        with self.driver.session() as session:
            result = session.execute_read(
                self._get_relationships_tx, skip, limit
            )
            return [Relationship(**rel_data) for rel_data in result]

    @staticmethod
    def _get_relationships_tx(tx, skip: int, limit: int):
        """获取关系列表的事务函数"""
        query = (
            "MATCH (a)-[r]->(b) "
            "RETURN r "
            "SKIP $skip LIMIT $limit"
        )
        result = tx.run(query, skip=skip, limit=limit)
        relationships = []
        for record in result:
            relationship = record["r"]
            # 处理日期时间字段
            created_at = relationship.get("created_at")
            
            # 如果日期时间字段是Neo4j的DateTime类型，需要转换为Python datetime
            if hasattr(created_at, 'to_native'):
                created_at = created_at.to_native()
                
            relationships.append({
                "id": relationship["id"],
                "source_node_id": relationship["source_node_id"],
                "target_node_id": relationship["target_node_id"],
                "relation_type": relationship.type,
                "properties": dict(relationship.get("properties", {})),
                "created_at": created_at
            })
        return relationships

    def delete_relationship(self, relationship_id: str) -> bool:
        """
        删除关系
        """
        with self.driver.session() as session:
            result = session.execute_write(
                self._delete_relationship_tx, relationship_id
            )
            return result

    @staticmethod
    def _delete_relationship_tx(tx, relationship_id: str):
        """删除关系的事务函数"""
        query = (
            "MATCH ()-[r {id: $relationship_id}]->() "
            "DELETE r"
        )
        result = tx.run(query, relationship_id=relationship_id)
        # Neo4j的summary统计中，deleted_relationships表示删除的关系数
        summary = result.consume()
        return summary.counters.relationships_deleted > 0

    def search_nodes(self, query: str) -> List[Node]:
        """
        根据关键词搜索节点
        """
        with self.driver.session() as session:
            result = session.execute_read(
                self._search_nodes_tx, query
            )
            return [Node(**node_data) for node_data in result]

    @staticmethod
    def _search_nodes_tx(tx, search_query: str):
        """搜索节点的事务函数"""
        # 搜索节点名称中包含关键词的节点
        # 由于属性已扁平化，我们需要检查所有非系统字段
        cypher_query = (
            "MATCH (n) "
            "WHERE n.name CONTAINS $search_query "
            "RETURN n"
        )
        result = tx.run(cypher_query, search_query=search_query)
        nodes = []
        for record in result:
            node = record["n"]
            # 处理日期时间字段
            created_at = node.get("created_at")
            updated_at = node.get("updated_at")
            
            # 如果日期时间字段是Neo4j的DateTime类型，需要转换为Python datetime
            if hasattr(created_at, 'to_native'):
                created_at = created_at.to_native()
            if hasattr(updated_at, 'to_native'):
                updated_at = updated_at.to_native()
                
            # 获取扁平化的属性，排除系统字段
            properties = {}
            exclude_fields = {"id", "name", "created_at", "updated_at"}
            for key, value in node.items():
                if key not in exclude_fields:
                    properties[key] = value
                
            nodes.append({
                "id": node["id"],
                "name": node["name"],
                "label": list(node.labels)[0] if node.labels else "Unknown",
                "properties": properties,
                "created_at": created_at,
                "updated_at": updated_at
            })
        return nodes

    def get_subgraph(self, node_id: str, depth: int = 2) -> Dict[str, Any]:
        """
        获取以指定节点为中心的子图
        """
        with self.driver.session() as session:
            result = session.execute_read(
                self._get_subgraph_tx, node_id, depth
            )
            return result

    @staticmethod
    def _get_subgraph_tx(tx, node_id: str, depth: int):
        """获取子图的事务函数"""
        # 使用可变长度路径获取子图
        query = (
            "MATCH (center {id: $node_id}) "
            "MATCH (center)-[*0..$depth]-(subgraph) "
            "MATCH (a)-[r]->(b) "
            "WHERE a IN nodes(subgraph) AND b IN nodes(subgraph) "
            "RETURN collect(DISTINCT a) AS nodes, collect(DISTINCT r) AS relationships"
        )
        
        result = tx.run(query, node_id=node_id, depth=depth)
        record = result.single()
        
        if record:
            nodes = []
            for node in record["nodes"]:
                # 处理日期时间字段
                created_at = node.get("created_at")
                updated_at = node.get("updated_at")
                
                # 如果日期时间字段是Neo4j的DateTime类型，需要转换为Python datetime
                if hasattr(created_at, 'to_native'):
                    created_at = created_at.to_native()
                if hasattr(updated_at, 'to_native'):
                    updated_at = updated_at.to_native()
                    
                # 获取扁平化的属性，排除系统字段
                properties = {}
                exclude_fields = {"id", "name", "created_at", "updated_at"}
                for key, value in node.items():
                    if key not in exclude_fields:
                        properties[key] = value
                    
                nodes.append({
                    "id": node["id"],
                    "name": node["name"],
                    "label": list(node.labels)[0] if node.labels else "Unknown",
                    "properties": properties,
                    "created_at": created_at,
                    "updated_at": updated_at
                })
            
            relationships = []
            for relationship in record["relationships"]:
                # 处理日期时间字段
                created_at = relationship.get("created_at")
                
                # 如果日期时间字段是Neo4j的DateTime类型，需要转换为Python datetime
                if hasattr(created_at, 'to_native'):
                    created_at = created_at.to_native()
                    
                relationships.append({
                    "id": relationship["id"],
                    "source_node_id": relationship["source_node_id"],
                    "target_node_id": relationship["target_node_id"],
                    "relation_type": relationship["_type"] if "_type" in relationship else "Unknown",
                    "properties": relationship.get("properties", {}),
                    "created_at": created_at
                })
            
            return {
                "nodes": nodes,
                "relationships": relationships
            }
        
        return {"nodes": [], "relationships": []}

    def clear_all_data(self) -> bool:
        """
        清除所有知识图谱数据（节点和关系）
        """
        with self.driver.session() as session:
            result = session.execute_write(
                self._clear_all_data_tx
            )
            return result

    @staticmethod
    def _clear_all_data_tx(tx):
        """清除所有数据的事务函数"""
        # 先删除所有关系，再删除所有节点
        # MATCH ()-[r]->() DELETE r 删除所有关系
        # MATCH (n) DELETE n 删除所有节点
        try:
            # 删除所有关系
            rel_query = "MATCH ()-[r]->() DELETE r"
            rel_result = tx.run(rel_query)
            rel_summary = rel_result.consume()
            
            # 删除所有节点
            node_query = "MATCH (n) DELETE n"
            node_result = tx.run(node_query)
            node_summary = node_result.consume()
            
            # 返回成功
            return True
        except Exception as e:
            print(f"清除所有数据时发生错误: {e}")
            return False