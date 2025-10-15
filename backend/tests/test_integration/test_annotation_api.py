"""
iAnctChinese 标注管理API集成测试
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

class TestAnnotationAPI:
    """标注管理API测试类"""
    
    def test_create_annotation(self, test_annotation_data):
        """测试创建标注API"""
        response = client.post("/api/v1/annotations/", json=test_annotation_data)
        assert response.status_code == 200
        data = response.json()
        assert data["text_id"] == test_annotation_data["text_id"]
        assert data["start_pos"] == test_annotation_data["start_pos"]
        assert data["end_pos"] == test_annotation_data["end_pos"]
        assert data["label"] == test_annotation_data["label"]
        assert data["content"] == test_annotation_data["content"]
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data
        
    def test_get_annotations(self):
        """测试获取标注列表API"""
        response = client.get("/api/v1/annotations/")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        
    def test_get_annotation(self, test_annotation_data):
        """测试获取标注详情API"""
        # 先创建一个标注
        create_response = client.post("/api/v1/annotations/", json=test_annotation_data)
        assert create_response.status_code == 200
        created_annotation = create_response.json()
        
        # 获取标注详情
        response = client.get(f"/api/v1/annotations/{created_annotation['id']}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == created_annotation["id"]
        assert data["text_id"] == test_annotation_data["text_id"]
        assert data["start_pos"] == test_annotation_data["start_pos"]
        assert data["end_pos"] == test_annotation_data["end_pos"]
        assert data["label"] == test_annotation_data["label"]
        assert data["content"] == test_annotation_data["content"]
        
    def test_update_annotation(self, test_annotation_data):
        """测试更新标注API"""
        # 先创建一个标注
        create_response = client.post("/api/v1/annotations/", json=test_annotation_data)
        assert create_response.status_code == 200
        created_annotation = create_response.json()
        
        # 更新标注
        update_data = {
            "label": "updated_entity",
            "content": "更新后的实体"
        }
        response = client.put(f"/api/v1/annotations/{created_annotation['id']}", json=update_data)
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == created_annotation["id"]
        assert data["label"] == update_data["label"]
        assert data["content"] == update_data["content"]
        assert data["updated_at"] != data["created_at"]
        
    def test_delete_annotation(self, test_annotation_data):
        """测试删除标注API"""
        # 先创建一个标注
        create_response = client.post("/api/v1/annotations/", json=test_annotation_data)
        assert create_response.status_code == 200
        created_annotation = create_response.json()
        
        # 删除标注
        response = client.delete(f"/api/v1/annotations/{created_annotation['id']}")
        assert response.status_code == 200
        
        # 验证标注已被删除
        get_response = client.get(f"/api/v1/annotations/{created_annotation['id']}")
        assert get_response.status_code == 404