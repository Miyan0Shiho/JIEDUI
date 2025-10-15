"""
iAnctChinese 标注数据模型
"""

from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class AnnotationBase(BaseModel):
    """标注基础模型"""
    text_id: str
    start_pos: int
    end_pos: int
    content: str
    type: str  # POS, NER, Relation
    tag: str

class AnnotationCreate(AnnotationBase):
    """创建标注模型"""
    pass

class AnnotationUpdate(AnnotationBase):
    """更新标注模型"""
    pass

class AnnotationInDBBase(AnnotationBase):
    """数据库中标注基础模型"""
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Annotation(AnnotationInDBBase):
    """标注模型"""
    pass

class AnnotationInDB(AnnotationInDBBase):
    """数据库中标注模型"""
    pass