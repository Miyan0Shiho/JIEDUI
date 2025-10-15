"""
iAnctChinese 规则分词器单元测试
"""

import pytest
from app.services.segmentation_service import RuleBasedSegmenter

class TestRuleBasedSegmenter:
    """规则分词器测试类"""
    
    def test_segment_simple_text(self):
        """测试简单文本分词"""
        segmenter = RuleBasedSegmenter()
        text = "这是一个简单的测试文本"
        
        result = segmenter.segment(text)
        
        # 验证返回结果
        assert isinstance(result, list)
        assert len(result) > 0
        assert all(isinstance(segment, str) for segment in result)
        
    def test_segment_ancient_chinese_text(self):
        """测试古汉语文本分词"""
        segmenter = RuleBasedSegmenter()
        text = "孔子曰：学而时习之，不亦说乎？"
        
        result = segmenter.segment(text)
        
        # 验证返回结果
        assert isinstance(result, list)
        assert len(result) > 0
        assert all(isinstance(segment, str) for segment in result)
        # 验证是否识别了古汉语词汇
        assert "孔子" in result or "曰" in result
        
    def test_segment_complex_ancient_chinese_text(self):
        """测试复杂古汉语文本分词"""
        segmenter = RuleBasedSegmenter()
        text = "孟子曰：天时不如地利，地利不如人和。"
        
        result = segmenter.segment(text)
        
        # 验证返回结果
        assert isinstance(result, list)
        assert len(result) > 0
        assert all(isinstance(segment, str) for segment in result)
        # 验证是否识别了古汉语词汇
        assert "孟子" in result or "曰" in result
        
    def test_segment_empty_text(self):
        """测试空文本分词"""
        segmenter = RuleBasedSegmenter()
        
        with pytest.raises(ValueError):
            segmenter.segment("")
            
    def test_segment_none_text(self):
        """测试None文本分词"""
        segmenter = RuleBasedSegmenter()
        
        with pytest.raises(ValueError):
            segmenter.segment(None)