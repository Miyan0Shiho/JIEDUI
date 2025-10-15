"""
iAnctChinese 文本数据模型
"""

from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class TextBase(BaseModel):
    """文本基础模型"""
    title: str
    content: str

class TextCreate(TextBase):
    """创建文本模型"""
    pass

class TextUpdate(TextBase):
    """更新文本模型"""
    pass

class TextInDBBase(TextBase):
    """数据库中文本基础模型"""
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Text(TextInDBBase):
    """文本模型"""
    pass

class TextInDB(TextInDBBase):
    """数据库中文本模型"""
    pass