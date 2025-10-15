"""
iAnctChinese 分词数据模型
"""

from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

class SegmentBase(BaseModel):
    """分词基础模型"""
    text_id: str
    method: str  # rule, jieba, model
    confidence: float

class SegmentCreate(SegmentBase):
    """创建分词模型"""
    segments: List[str]

class SegmentUpdate(SegmentBase):
    """更新分词模型"""
    pass

class SegmentInDBBase(SegmentBase):
    """数据库中分词基础模型"""
    id: str
    segments: List[str]
    created_at: datetime

    class Config:
        orm_mode = True

class Segment(SegmentInDBBase):
    """分词模型"""
    pass

class SegmentInDB(SegmentInDBBase):
    """数据库中分词模型"""
    pass