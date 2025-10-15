"""
iAnctChinese 文本服务单元测试
"""

import pytest
from datetime import datetime
from app.schemas.text import TextCreate
from app.services.text_service import TextService

class TestTextService:
    """文本服务测试类"""
    
    def test_create_text(self):
        """测试创建文本"""
        service = TextService()
        text_data = TextCreate(
            title="测试文本",
            content="这是一个测试文本"
        )
        
        result = service.create_text(text_data)
        
        # 验证返回结果
        assert result.title == text_data.title
        assert result.content == text_data.content
        assert isinstance(result.id, str)
        assert len(result.id) > 0
        assert isinstance(result.created_at, datetime)
        assert isinstance(result.updated_at, datetime)
        assert result.created_at == result.updated_at
        
    def test_update_text(self):
        """测试更新文本"""
        service = TextService()
        text_id = "test_id"
        original_time = datetime.now()
        
        # 创建更新数据
        from app.schemas.text import TextUpdate
        update_data = TextUpdate(
            title="更新后的标题",
            content="更新后的内容"
        )
        
        result = service.update_text(text_id, update_data)
        
        # 验证返回结果
        assert result.id == text_id
        assert result.title == update_data.title
        assert result.content == update_data.content
        assert isinstance(result.updated_at, datetime)