"""
iAnctChinese 分词服务单元测试
"""

import pytest
from app.services.segmentation_service import RuleBasedSegmenter

class TestRuleBasedSegmenter:
    """基于规则的分词器测试类"""
    
    def test_segment_simple_text(self):
        """测试简单文本分词"""
        segmenter = RuleBasedSegmenter()
        text = "孔子曰"
        expected = ["孔子", "曰"]
        result = segmenter.segment(text)
        assert result == expected
  
    def test_segment_complex_text(self):
        """测试复杂文本分词"""
        segmenter = RuleBasedSegmenter()
        text = "学而时习之不亦说乎"
        # 注意：这里的结果根据实际实现可能会有所不同
        expected = ["学", "而", "时", "习", "之", "不亦", "说", "乎"]
        result = segmenter.segment(text)
        assert result == expected
        
    def test_segment_empty_text(self):
        """测试空文本分词"""
        segmenter = RuleBasedSegmenter()
        text = ""
        with pytest.raises(ValueError):
            segmenter.segment(text)
            
    def test_segment_none_text(self):
        """测试None文本分词"""
        segmenter = RuleBasedSegmenter()
        text = None
        with pytest.raises(ValueError):
            segmenter.segment(text)