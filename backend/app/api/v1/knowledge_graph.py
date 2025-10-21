"""
iAnctChinese 知识图谱 API
"""

from typing import List, Dict, Any
from fastapi import APIRouter, HTTPException, Query

from schemas.knowledge_graph import NodeCreate, Node, RelationshipCreate, Relationship
from services.knowledge_graph_service import KnowledgeGraphService

router = APIRouter()

# 初始化知识图谱服务
knowledge_graph_service = KnowledgeGraphService()


@router.post("/knowledge-graph/nodes/", response_model=Node)
async def create_node(node: NodeCreate):
    """
    创建知识图谱节点
    """
    try:
        created_node = knowledge_graph_service.create_node(node)
        return created_node
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/knowledge-graph/nodes/{node_id}", response_model=Node)
async def read_node(node_id: str):
    """
    获取指定节点信息
    """
    try:
        node = knowledge_graph_service.get_node(node_id)
        if not node:
            raise HTTPException(status_code=404, detail="Node not found")
        return node
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.get("/knowledge-graph/nodes/", response_model=List[Node])
async def read_nodes(
    skip: int = 0,
    limit: int = 100,
    label: str = Query(None, description="节点标签过滤")
):
    """
    获取节点列表，支持按标签过滤
    """
    try:
        nodes = knowledge_graph_service.get_nodes(skip, limit, label)
        return nodes
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.put("/knowledge-graph/nodes/{node_id}", response_model=Node)
async def update_node(node_id: str, node: NodeCreate):
    """
    更新节点信息
    """
    try:
        updated_node = knowledge_graph_service.update_node(node_id, node)
        if not updated_node:
            raise HTTPException(status_code=404, detail="Node not found")
        return updated_node
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.delete("/knowledge-graph/nodes/{node_id}")
async def delete_node(node_id: str):
    """
    删除节点
    """
    try:
        result = knowledge_graph_service.delete_node(node_id)
        if not result:
            raise HTTPException(status_code=404, detail="Node not found")
        return {"message": "Node deleted successfully"}
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.post("/knowledge-graph/relationships/", response_model=Relationship)
async def create_relationship(relationship: RelationshipCreate):
    """
    创建节点间关系
    """
    try:
        created_relationship = knowledge_graph_service.create_relationship(relationship)
        return created_relationship
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/knowledge-graph/relationships/{relationship_id}", response_model=Relationship)
async def read_relationship(relationship_id: str):
    """
    获取指定关系信息
    """
    try:
        relationship = knowledge_graph_service.get_relationship(relationship_id)
        if not relationship:
            raise HTTPException(status_code=404, detail="Relationship not found")
        return relationship
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.get("/knowledge-graph/relationships/", response_model=List[Relationship])
async def read_relationships(skip: int = 0, limit: int = 100):
    """
    获取关系列表
    """
    try:
        relationships = knowledge_graph_service.get_relationships(skip, limit)
        return relationships
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.delete("/knowledge-graph/relationships/{relationship_id}")
async def delete_relationship(relationship_id: str):
    """
    删除关系
    """
    try:
        result = knowledge_graph_service.delete_relationship(relationship_id)
        if not result:
            raise HTTPException(status_code=404, detail="Relationship not found")
        return {"message": "Relationship deleted successfully"}
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.get("/knowledge-graph/search", response_model=List[Node])
async def search_nodes(query: str = Query(..., description="搜索关键词")):
    """
    根据关键词搜索节点
    """
    try:
        nodes = knowledge_graph_service.search_nodes(query)
        return nodes
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.get("/knowledge-graph/subgraph/{node_id}", response_model=Dict[str, Any])
async def get_subgraph(
    node_id: str,
    depth: int = Query(2, description="搜索深度")
):
    """
    获取以指定节点为中心的子图
    """
    try:
        subgraph = knowledge_graph_service.get_subgraph(node_id, depth)
        return subgraph
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.delete("/knowledge-graph/clear-all/")
async def clear_all_knowledge_graph_data():
    """
    清除所有知识图谱数据（节点和关系）
    """
    try:
        result = knowledge_graph_service.clear_all_data()
        if result:
            return {"message": "All knowledge graph data cleared successfully"}
        else:
            raise HTTPException(status_code=500, detail="Failed to clear knowledge graph data")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc