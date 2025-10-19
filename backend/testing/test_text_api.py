"""
iAnctChinese 文本API测试
2025-1-15 23:12:41 [Trae] 创建文本API测试文件
"""

import pytest


class TestTextAPI:
    """文本API测试"""

    def test_create_text(self, client):
        """测试创建文本"""
        payload = {
            "title": "测试文本标题",
            "content": "这是测试文本的内容。"
        }
        
        response = client.post("/api/v1/texts/", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert "id" in data
        assert data["title"] == "测试文本标题"
        assert data["content"] == "这是测试文本的内容。"

    def test_read_texts(self, client):
        """测试读取文本列表"""
        response = client.get("/api/v1/texts/")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)

    def test_read_text(self, client):
        """测试读取单个文本"""
        # 先创建一个文本
        payload = {
            "title": "测试文本标题2",
            "content": "这是另一个测试文本的内容。"
        }
        
        response = client.post("/api/v1/texts/", json=payload)
        assert response.status_code == 200
        data = response.json()
        text_id = data["id"]
        
        # 然后读取这个文本
        response = client.get(f"/api/v1/texts/{text_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == text_id
        assert data["title"] == "测试文本标题2"

    def test_update_text(self, client):
        """测试更新文本"""
        # 先创建一个文本
        payload = {
            "title": "原始标题",
            "content": "原始内容"
        }
        
        response = client.post("/api/v1/texts/", json=payload)
        assert response.status_code == 200
        data = response.json()
        text_id = data["id"]
        
        # 然后更新这个文本
        update_payload = {
            "title": "更新后的标题",
            "content": "更新后的内容"
        }
        
        response = client.put(f"/api/v1/texts/{text_id}", json=update_payload)
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == text_id
        assert data["title"] == "更新后的标题"
        assert data["content"] == "更新后的内容"

    def test_delete_text(self, client):
        """测试删除文本"""
        # 先创建一个文本
        payload = {
            "title": "待删除标题",
            "content": "待删除内容"
        }
        
        response = client.post("/api/v1/texts/", json=payload)
        assert response.status_code == 200
        data = response.json()
        text_id = data["id"]
        
        # 然后删除这个文本
        response = client.delete(f"/api/v1/texts/{text_id}")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        
        # 验证文本已被删除
        response = client.get(f"/api/v1/texts/{text_id}")
        assert response.status_code == 404