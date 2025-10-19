"""
iAnctChinese 分词服务测试
2025-1-15 23:12:41 [Trae] 创建分词服务测试文件
"""

import pytest
from unittest.mock import patch, MagicMock

# 在测试文件中直接导入ollama模块
import ollama

from app.services.segmentation_service import (
    RuleBasedSegmenter,
    JiebaSegmenter,
    OllamaSegmenter,
    QwenSegmenter,
    get_ollama_segmenter,
    get_qwen_segmenter
)


class TestRuleBasedSegmenter:
    """基于规则的分词器测试"""

    def test_segment_empty_text(self):
        """测试空文本分词"""
        segmenter = RuleBasedSegmenter()
        with pytest.raises(ValueError, match="Text cannot be empty"):
            segmenter.segment("")

    def test_segment_simple_text(self):
        """测试简单文本分词"""
        segmenter = RuleBasedSegmenter()
        result = segmenter.segment("孔子曰")
        assert "孔子" in result
        assert "曰" in result

    def test_segment_complex_text(self):
        """测试复杂文本分词"""
        segmenter = RuleBasedSegmenter()
        text = "孔子曰：学而时习之，不亦说乎？"
        result = segmenter.segment(text)
        # 检查是否包含特定词汇
        assert "孔子" in result or "孔子曰" in result


class TestJiebaSegmenter:
    """jieba分词器测试"""

    def test_segment_empty_text(self):
        """测试空文本分词"""
        segmenter = JiebaSegmenter()
        with pytest.raises(ValueError, match="Text cannot be empty"):
            segmenter.segment("")

    def test_segment_simple_text(self):
        """测试简单文本分词"""
        segmenter = JiebaSegmenter()
        result = segmenter.segment("孔子曰")
        assert isinstance(result, list)
        assert len(result) > 0


class TestOllamaSegmenter:
    """Ollama分词器测试"""

    def test_init_default(self):
        """测试默认初始化"""
        segmenter = OllamaSegmenter()
        assert segmenter.model_name == "qwen3:0.6b"

    def test_segment_empty_text(self):
        """测试空文本分词"""
        segmenter = OllamaSegmenter()
        with pytest.raises(ValueError, match="Text cannot be empty"):
            segmenter.segment("")

    @patch('app.services.segmentation_service.OllamaSegmenter._ensure_client')
    def test_segment_success(self, mock_ensure_client):
        """测试成功分词"""
        # 模拟Ollama客户端
        mock_client = MagicMock()
        mock_client.chat.return_value = {
            "message": {
                "content": "孔|子|曰"
            }
        }
        mock_ensure_client.return_value = mock_client
        
        segmenter = OllamaSegmenter()
        result = segmenter.segment("孔子曰")
        assert isinstance(result, list)
        assert "孔" in result

    @patch('app.services.segmentation_service.OllamaSegmenter._ensure_client')
    def test_segment_fallback(self, mock_ensure_client):
        """测试分词失败回退"""
        # 模拟Ollama客户端异常
        mock_client = MagicMock()
        mock_client.chat.side_effect = Exception("Connection failed")
        mock_ensure_client.return_value = mock_client
        
        segmenter = OllamaSegmenter()
        result = segmenter.segment("孔子曰")
        # 回退到按字切分
        assert result == ["孔", "子", "曰"]


class TestQwenSegmenter:
    """Qwen分词器测试"""

    def test_init_default(self):
        """测试默认初始化"""
        segmenter = QwenSegmenter()
        assert segmenter.max_new_tokens == 256

    def test_segment_empty_text(self):
        """测试空文本分词"""
        segmenter = QwenSegmenter()
        with pytest.raises(ValueError, match="Text cannot be empty"):
            segmenter.segment("")


def test_get_ollama_segmenter():
    """测试获取Ollama分词器单例"""
    # 重置全局变量
    import app.services.segmentation_service as seg_service
    seg_service._ollama_segmenter = None
    
    segmenter1 = get_ollama_segmenter()
    segmenter2 = get_ollama_segmenter()
    
    assert segmenter1 is segmenter2


def test_get_qwen_segmenter():
    """测试获取Qwen分词器单例"""
    # 重置全局变量
    import app.services.segmentation_service as seg_service
    seg_service._qwen_segmenter = None
    
    segmenter1 = get_qwen_segmenter()
    segmenter2 = get_qwen_segmenter()
    
    assert segmenter1 is segmenter2