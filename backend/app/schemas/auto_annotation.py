"""
iAnctChinese 自动标注数据 Schema
"""

from datetime import datetime
from typing import List, Dict, Any, Optional

from pydantic import BaseModel


class AutoAnnotationBase(BaseModel):
    """自动标注基础模型"""
    text_id: str
    content: str
    annotations: List[Dict[str, Any]]  # 标注结果列表
    method: str  # 标注方法
    confidence: float  # 置信度


class AutoAnnotationCreate(AutoAnnotationBase):
    """创建自动标注模型"""
    pass


class AutoAnnotationUpdate(BaseModel):
    """更新自动标注模型"""
    annotations: Optional[List[Dict[str, Any]]] = None
    method: Optional[str] = None
    confidence: Optional[float] = None


class AutoAnnotationInDBBase(AutoAnnotationBase):
    """数据库中自动标注的基础模型"""
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


class AutoAnnotation(AutoAnnotationInDBBase):
    """自动标注响应模型"""
    pass


class AutoAnnotationInDB(AutoAnnotationInDBBase):
    """数据库中自动标注模型"""
    pass