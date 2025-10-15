"""
iAnctChinese 文本数据Schema
"""

from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class TextBase(BaseModel):
    """文本基础Schema"""
    title: str
    content: str

class TextCreate(TextBase):
    """创建文本Schema"""
    pass

class TextUpdate(TextBase):
    """更新文本Schema"""
    pass

class TextInDBBase(TextBase):
    """数据库中文本基础Schema"""
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class Text(TextInDBBase):
    """文本Schema"""
    pass

class TextInDB(TextInDBBase):
    """数据库中文本Schema"""
    pass