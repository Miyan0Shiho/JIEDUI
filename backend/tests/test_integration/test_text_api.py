"""
iAnctChinese 文本管理API集成测试
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

class TestTextAPI:
    """文本管理API测试类"""
    
    def test_create_text(self, test_text_data):
        """测试创建文本API"""
        response = client.post("/api/v1/texts/", json=test_text_data)
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == test_text_data["title"]
        assert data["content"] == test_text_data["content"]
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data
        
    def test_get_texts(self):
        """测试获取文本列表API"""
        response = client.get("/api/v1/texts/")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        
    def test_get_text(self, test_text_data):
        """测试获取文本详情API"""
        # 先创建一个文本
        create_response = client.post("/api/v1/texts/", json=test_text_data)
        assert create_response.status_code == 200
        created_text = create_response.json()
        
        # 获取文本详情
        response = client.get(f"/api/v1/texts/{created_text['id']}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == created_text["id"]
        assert data["title"] == test_text_data["title"]
        assert data["content"] == test_text_data["content"]
        
    def test_update_text(self, test_text_data):
        """测试更新文本API"""
        # 先创建一个文本
        create_response = client.post("/api/v1/texts/", json=test_text_data)
        assert create_response.status_code == 200
        created_text = create_response.json()
        
        # 更新文本
        update_data = {
            "title": "更新后的标题",
            "content": "更新后的内容"
        }
        response = client.put(f"/api/v1/texts/{created_text['id']}", json=update_data)
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == created_text["id"]
        assert data["title"] == update_data["title"]
        assert data["content"] == update_data["content"]
        assert data["updated_at"] != data["created_at"]
        
    def test_delete_text(self, test_text_data):
        """测试删除文本API"""
        # 先创建一个文本
        create_response = client.post("/api/v1/texts/", json=test_text_data)
        assert create_response.status_code == 200
        created_text = create_response.json()
        
        # 删除文本
        response = client.delete(f"/api/v1/texts/{created_text['id']}")
        assert response.status_code == 200
        
        # 验证文本已被删除
        get_response = client.get(f"/api/v1/texts/{created_text['id']}")
        assert get_response.status_code == 404