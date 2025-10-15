"""
iAnctChinese 自动分词API集成测试
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

class TestSegmentationAPI:
    """自动分词API测试类"""
    
    def test_create_segmentation(self, test_segment_data):
        """测试创建分词API"""
        response = client.post("/api/v1/segmentations/", json=test_segment_data)
        assert response.status_code == 200
        data = response.json()
        assert data["text_id"] == test_segment_data["text_id"]
        assert "segments" in data
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data
        
    def test_get_segmentation(self, test_segment_data):
        """测试获取分词结果API"""
        # 先创建一个分词结果
        create_response = client.post("/api/v1/segmentations/", json=test_segment_data)
        assert create_response.status_code == 200
        created_segment = create_response.json()
        
        # 获取分词结果
        response = client.get(f"/api/v1/segmentations/{created_segment['id']}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == created_segment["id"]
        assert data["text_id"] == test_segment_data["text_id"]
        
    def test_update_segmentation(self, test_segment_data):
        """测试更新分词结果API"""
        # 先创建一个分词结果
        create_response = client.post("/api/v1/segmentations/", json=test_segment_data)
        assert create_response.status_code == 200
        created_segment = create_response.json()
        
        # 更新分词结果
        update_data = {
            "segments": ["更新", "后", "的", "分词", "结果"]
        }
        response = client.put(f"/api/v1/segmentations/{created_segment['id']}", json=update_data)
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == created_segment["id"]
        assert data["segments"] == update_data["segments"]
        assert data["updated_at"] != data["created_at"]