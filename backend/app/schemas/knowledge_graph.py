"""
iAnctChinese 知识图谱数据模型
"""

from typing import Dict, Any, Optional, List
from pydantic import BaseModel, Field
from datetime import datetime
import uuid


class NodeBase(BaseModel):
    """节点基础模型"""
    name: str = Field(..., description="节点名称")
    label: str = Field(..., description="节点标签/类型")
    properties: Dict[str, Any] = Field(default_factory=dict, description="节点属性")


class NodeCreate(NodeBase):
    """创建节点模型"""
    pass


class NodeUpdate(NodeBase):
    """更新节点模型"""
    name: Optional[str] = None
    label: Optional[str] = None
    properties: Optional[Dict[str, Any]] = None


class NodeInDBBase(NodeBase):
    """数据库中节点的基础模型"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), description="节点唯一标识")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="创建时间")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="更新时间")

    class Config:
        orm_mode = True


class Node(NodeInDBBase):
    """节点响应模型"""
    pass


class RelationshipBase(BaseModel):
    """关系基础模型"""
    source_node_id: str = Field(..., description="源节点ID")
    target_node_id: str = Field(..., description="目标节点ID")
    relation_type: str = Field(..., description="关系类型")
    properties: Dict[str, Any] = Field(default_factory=dict, description="关系属性")


class RelationshipCreate(RelationshipBase):
    """创建关系模型"""
    pass


class RelationshipUpdate(RelationshipBase):
    """更新关系模型"""
    source_node_id: Optional[str] = None
    target_node_id: Optional[str] = None
    relation_type: Optional[str] = None
    properties: Optional[Dict[str, Any]] = None


class RelationshipInDBBase(RelationshipBase):
    """数据库中关系的基础模型"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), description="关系唯一标识")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="创建时间")

    class Config:
        orm_mode = True


class Relationship(RelationshipInDBBase):
    """关系响应模型"""
    pass


class SubgraphResponse(BaseModel):
    """子图响应模型"""
    nodes: List[Node]
    relationships: List[Relationship]