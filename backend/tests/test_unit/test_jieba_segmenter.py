"""
iAnctChinese jieba分词器单元测试
"""

import pytest
from app.services.segmentation_service import JiebaSegmenter

class TestJiebaSegmenter:
    """jieba分词器测试类"""
    
    def test_segment_chinese_text(self):
        """测试中文文本分词"""
        segmenter = JiebaSegmenter()
        text = "这是一个测试文本"
        
        result = segmenter.segment(text)
        
        # 验证返回结果
        assert isinstance(result, list)
        assert len(result) > 0
        assert all(isinstance(segment, str) for segment in result)
        assert all(len(segment.strip()) > 0 for segment in result)
        
    def test_segment_ancient_chinese_text(self):
        """测试古汉语文本分词"""
        segmenter = JiebaSegmenter()
        text = "学而时习之，不亦说乎？"
        
        result = segmenter.segment(text)
        
        # 验证返回结果
        assert isinstance(result, list)
        assert len(result) > 0
        assert all(isinstance(segment, str) for segment in result)
        
    def test_segment_empty_text(self):
        """测试空文本分词"""
        segmenter = JiebaSegmenter()
        
        with pytest.raises(ValueError):
            segmenter.segment("")
            
    def test_segment_whitespace_text(self):
        """测试空白文本分词"""
        segmenter = JiebaSegmenter()
        text = "   "
        
        result = segmenter.segment(text)
        
        # 验证返回结果
        assert isinstance(result, list)
        # jieba对纯空白文本可能返回空列表或过滤掉空白
        assert all(len(segment.strip()) > 0 for segment in result)