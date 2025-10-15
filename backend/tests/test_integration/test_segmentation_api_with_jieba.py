"""
iAnctChinese 基于jieba的分词API集成测试
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

class TestJiebaSegmentationAPI:
    """基于jieba的分词API测试类"""
    
    def test_create_segmentation_with_jieba_method(self):
        """测试使用jieba方法创建分词"""
        segment_data = {
            "text_id": "test_text_id",
            "text": "这是一个测试文本",
            "segments": [],
            "method": "jieba",
            "confidence": 0.95
        }
        
        response = client.post("/api/v1/segmentation/", json=segment_data)
        assert response.status_code == 200
        data = response.json()
        assert data["text_id"] == segment_data["text_id"]
        assert data["method"] == segment_data["method"]
        assert data["confidence"] == segment_data["confidence"]
        assert "segments" in data
        assert isinstance(data["segments"], list)
        assert len(data["segments"]) > 0
        assert "id" in data
        assert "created_at" in data
        
    def test_auto_segmentation_with_jieba(self):
        """测试自动分词接口使用jieba方法"""
        text_id = "test_text_id"
        text = "学而时习之，不亦说乎？"
        
        # 直接发送文本内容作为请求体
        response = client.post(
            f"/api/v1/segmentation/auto/{text_id}?method=jieba",
            data=text,
            headers={"Content-Type": "text/plain"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["text_id"] == text_id
        assert data["method"] == "jieba"
        assert data["confidence"] == 0.95
        assert "segments" in data
        assert isinstance(data["segments"], list)
        assert len(data["segments"]) > 0
        assert "id" in data
        assert "created_at" in data
        
    def test_auto_segmentation_with_rule_based(self):
        """测试自动分词接口使用规则方法"""
        text_id = "test_text_id"
        text = "孔子曰：学而时习之"
        
        # 直接发送文本内容作为请求体
        response = client.post(
            f"/api/v1/segmentation/auto/{text_id}?method=rule_based",
            data=text,
            headers={"Content-Type": "text/plain"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["text_id"] == text_id
        assert data["method"] == "rule_based"
        assert data["confidence"] == 0.8
        assert "segments" in data
        assert isinstance(data["segments"], list)
        assert len(data["segments"]) > 0
        assert "id" in data
        assert "created_at" in data
        
    def test_create_segmentation_without_method_default_to_jieba(self):
        """测试未指定分词方法时默认使用jieba"""
        segment_data = {
            "text_id": "test_text_id",
            "text": "这是一个测试文本",
            "segments": [],
            "method": "unknown_method",
            "confidence": 0.95
        }
        
        response = client.post("/api/v1/segmentation/", json=segment_data)
        assert response.status_code == 200
        data = response.json()
        # 应该使用jieba分词
        assert isinstance(data["segments"], list)
        assert len(data["segments"]) > 0