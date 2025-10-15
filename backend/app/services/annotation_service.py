"""
iAnctChinese 标注服务
"""

import uuid
from datetime import datetime
from app.schemas.annotation import Annotation, AnnotationCreate, AnnotationUpdate

class AnnotationService:
    """标注服务类"""
    
    def create_annotation(self, annotation_create: AnnotationCreate) -> Annotation:
        """
        创建标注
        
        Args:
            annotation_create: 标注创建数据
            
        Returns:
            Annotation: 创建的标注对象
        """
        # 生成唯一ID
        annotation_id = str(uuid.uuid4())
        
        # 创建时间
        now = datetime.now()
        
        # 构造标注对象
        annotation = Annotation(
            id=annotation_id,
            text_id=annotation_create.text_id,
            start_pos=annotation_create.start_pos,
            end_pos=annotation_create.end_pos,
            content=annotation_create.content,
            type=annotation_create.type,
            tag=annotation_create.tag,
            created_at=now,
            updated_at=now
        )
        
        return annotation
    
    def update_annotation(self, annotation_id: str, annotation_update: AnnotationUpdate) -> Annotation:
        """
        更新标注
        
        Args:
            annotation_id: 标注ID
            annotation_update: 标注更新数据
            
        Returns:
            Annotation: 更新的标注对象
        """
        # 获取当前时间
        now = datetime.now()
        
        # 构造更新后的标注对象
        annotation = Annotation(
            id=annotation_id,
            text_id=annotation_update.text_id,
            start_pos=annotation_update.start_pos,
            end_pos=annotation_update.end_pos,
            content=annotation_update.content,
            type=annotation_update.type,
            tag=annotation_update.tag,
            created_at=now,  # 在实际应用中应该从数据库获取
            updated_at=now
        )
        
        return annotation