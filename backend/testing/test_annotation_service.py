"""
iAnctChinese 标注服务测试
2025-1-15 23:12:41 [Trae] 创建标注服务测试文件
"""

import pytest
from datetime import datetime

from app.services.annotation_service import AnnotationService
from app.schemas.annotation import AnnotationCreate, AnnotationUpdate


class TestAnnotationService:
    """标注服务测试"""

    def test_create_annotation(self):
        """测试创建标注"""
        service = AnnotationService()
        annotation_create = AnnotationCreate(
            text_id="test-text-id",
            start_pos=0,
            end_pos=2,
            content="孔子",
            type="entity",
            tag="person"
        )
        
        result = service.create_annotation(annotation_create)
        
        assert result.id is not None
        assert result.text_id == "test-text-id"
        assert result.start_pos == 0
        assert result.end_pos == 2
        assert result.content == "孔子"
        assert result.type == "entity"
        assert result.tag == "person"
        assert isinstance(result.created_at, datetime)
        assert isinstance(result.updated_at, datetime)

    def test_update_annotation(self):
        """测试更新标注"""
        service = AnnotationService()
        annotation_id = "test-annotation-id"
        
        annotation_update = AnnotationUpdate(
            text_id="updated-text-id",
            start_pos=1,
            end_pos=3,
            content="更新内容",
            type="relation",
            tag="location"
        )
        
        result = service.update_annotation(annotation_id, annotation_update)
        
        assert result.id == annotation_id
        assert result.text_id == "updated-text-id"
        assert result.start_pos == 1
        assert result.end_pos == 3
        assert result.content == "更新内容"
        assert result.type == "relation"
        assert result.tag == "location"
        assert isinstance(result.created_at, datetime)
        assert isinstance(result.updated_at, datetime)