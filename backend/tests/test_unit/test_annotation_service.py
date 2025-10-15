"""
iAnctChinese 标注服务单元测试
"""

import pytest
from datetime import datetime
from app.schemas.annotation import AnnotationCreate
from app.services.annotation_service import AnnotationService

class TestAnnotationService:
    """标注服务测试类"""
    
    def test_create_annotation(self):
        """测试创建标注"""
        service = AnnotationService()
        annotation_data = AnnotationCreate(
            text_id="test_text_id",
            start_pos=0,
            end_pos=5,
            label="entity",
            content="测试实体"
        )
        
        result = service.create_annotation(annotation_data)
        
        # 验证返回结果
        assert result.text_id == annotation_data.text_id
        assert result.start_pos == annotation_data.start_pos
        assert result.end_pos == annotation_data.end_pos
        assert result.label == annotation_data.label
        assert result.content == annotation_data.content
        assert isinstance(result.id, str)
        assert len(result.id) > 0
        assert isinstance(result.created_at, datetime)
        assert isinstance(result.updated_at, datetime)
        assert result.created_at == result.updated_at
        
    def test_update_annotation(self):
        """测试更新标注"""
        service = AnnotationService()
        annotation_id = "test_annotation_id"
        original_time = datetime.now()
        
        # 创建更新数据
        from app.schemas.annotation import AnnotationUpdate
        update_data = AnnotationUpdate(
            label="updated_entity",
            content="更新后的实体"
        )
        
        result = service.update_annotation(annotation_id, update_data)
        
        # 验证返回结果
        assert result.id == annotation_id
        assert result.label == update_data.label
        assert result.content == update_data.content
        assert isinstance(result.updated_at, datetime)