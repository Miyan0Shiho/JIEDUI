"""
iAnctChinese 测试配置文件
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture(scope="module")
def client():
    """创建测试客户端"""
    with TestClient(app) as c:
        yield c

@pytest.fixture(scope="module")
def test_text_data():
    """测试文本数据"""
    return {
        "title": "测试文本",
        "content": "孔子曰：学而时习之，不亦说乎？"
    }

@pytest.fixture(scope="module")
def test_segment_data():
    """测试分词数据"""
    return {
        "text_id": "test_text_id",
        "segments": ["孔子", "曰", "：", "学", "而", "时", "习", "之", "，", "不亦", "说", "乎", "？"],
        "method": "rule",
        "confidence": 0.95
    }

@pytest.fixture(scope="module")
def test_annotation_data():
    """测试标注数据"""
    return {
        "text_id": "test_text_id",
        "start_pos": 0,
        "end_pos": 2,
        "content": "孔子",
        "type": "NER",
        "tag": "人物"
    }