"""
iAnctChinese 标注数据Schema
"""

from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class AnnotationBase(BaseModel):
    """标注基础Schema"""
    text_id: str
    start_pos: int
    end_pos: int
    content: str
    type: str  # POS, NER, Relation
    tag: str

class AnnotationCreate(AnnotationBase):
    """创建标注Schema"""
    pass

class AnnotationUpdate(AnnotationBase):
    """更新标注Schema"""
    pass

class AnnotationInDBBase(AnnotationBase):
    """数据库中标注基础Schema"""
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Annotation(AnnotationInDBBase):
    """标注Schema"""
    pass

class AnnotationInDB(AnnotationInDBBase):
    """数据库中标注Schema"""
    pass