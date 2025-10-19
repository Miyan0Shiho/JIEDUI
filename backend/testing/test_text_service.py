"""
iAnctChinese 文本服务测试
2025-1-15 23:12:41 [Trae] 创建文本服务测试文件
"""

import pytest
from datetime import datetime

from app.services.text_service import TextService
from app.schemas.text import TextCreate, TextUpdate


class TestTextService:
    """文本服务测试"""

    def test_create_text(self):
        """测试创建文本"""
        service = TextService()
        text_create = TextCreate(
            title="测试标题",
            content="测试内容"
        )
        
        result = service.create_text(text_create)
        
        assert result.id is not None
        assert result.title == "测试标题"
        assert result.content == "测试内容"
        assert isinstance(result.created_at, datetime)
        assert isinstance(result.updated_at, datetime)

    def test_update_text(self):
        """测试更新文本"""
        service = TextService()
        text_id = "test-id"
        
        text_update = TextUpdate(
            title="更新标题",
            content="更新内容"
        )
        
        result = service.update_text(text_id, text_update)
        
        assert result.id == text_id
        assert result.title == "更新标题"
        assert result.content == "更新内容"
        assert isinstance(result.created_at, datetime)
        assert isinstance(result.updated_at, datetime)