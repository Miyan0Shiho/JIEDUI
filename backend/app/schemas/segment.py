"""
iAnctChinese 分词数据Schema
"""

from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

class SegmentBase(BaseModel):
    """分词基础Schema"""
    text_id: str
    text: Optional[str] = None
    method: str  # rule_based, jieba, model
    confidence: float

class SegmentCreate(SegmentBase):
    """创建分词Schema"""
    segments: List[str]

class SegmentUpdate(SegmentBase):
    """更新分词Schema"""
    segments: Optional[List[str]] = None

class SegmentInDBBase(SegmentBase):
    """数据库中分词基础Schema"""
    id: str
    segments: List[str]
    created_at: datetime

    class Config:
        orm_mode = True

class Segment(SegmentInDBBase):
    """分词Schema"""
    pass

class SegmentInDB(SegmentInDBBase):
    """数据库中分词Schema"""
    pass