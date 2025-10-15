"""
iAnctChinese 文本服务
"""

import uuid
from datetime import datetime
from app.schemas.text import Text, TextCreate, TextUpdate

class TextService:
    """文本服务类"""
    
    def create_text(self, text_create: TextCreate) -> Text:
        """
        创建文本
        
        Args:
            text_create: 文本创建数据
            
        Returns:
            Text: 创建的文本对象
        """
        # 生成唯一ID
        text_id = str(uuid.uuid4())
        
        # 创建时间
        now = datetime.now()
        
        # 构造文本对象
        text = Text(
            id=text_id,
            title=text_create.title,
            content=text_create.content,
            created_at=now,
            updated_at=now
        )
        
        return text
    
    def update_text(self, text_id: str, text_update: TextUpdate) -> Text:
        """
        更新文本
        
        Args:
            text_id: 文本ID
            text_update: 文本更新数据
            
        Returns:
            Text: 更新的文本对象
        """
        # 获取当前时间
        now = datetime.now()
        
        # 构造更新后的文本对象
        text = Text(
            id=text_id,
            title=text_update.title,
            content=text_update.content,
            created_at=now,  # 在实际应用中应该从数据库获取
            updated_at=now
        )
        
        return text