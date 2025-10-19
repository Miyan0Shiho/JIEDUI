"""
iAnctChinese 标注API测试
2025-1-15 23:12:41 [Trae] 创建标注API测试文件
"""

import pytest


class TestAnnotationAPI:
    """标注API测试"""

    def test_create_annotation(self, client):
        """测试创建标注"""
        payload = {
            "text_id": "test-text-id",
            "start_pos": 0,
            "end_pos": 2,
            "content": "孔子",
            "type": "entity",
            "tag": "person"
        }
        
        response = client.post("/api/v1/annotations/", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert "id" in data
        assert data["text_id"] == "test-text-id"
        assert data["content"] == "孔子"
        assert data["type"] == "entity"
        assert data["tag"] == "person"

    def test_read_annotations(self, client):
        """测试读取标注列表"""
        # 先创建一个标注
        payload = {
            "text_id": "test-text-id-2",
            "start_pos": 0,
            "end_pos": 2,
            "content": "孔子",
            "type": "entity",
            "tag": "person"
        }
        
        response = client.post("/api/v1/annotations/", json=payload)
        assert response.status_code == 200
        
        # 然后读取该文本的所有标注
        response = client.get("/api/v1/annotations/test-text-id-2")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

    def test_update_annotation(self, client):
        """测试更新标注"""
        # 先创建一个标注
        payload = {
            "text_id": "test-text-id-3",
            "start_pos": 0,
            "end_pos": 2,
            "content": "孔子",
            "type": "entity",
            "tag": "person"
        }
        
        response = client.post("/api/v1/annotations/", json=payload)
        assert response.status_code == 200
        data = response.json()
        annotation_id = data["id"]
        
        # 然后更新这个标注
        update_payload = {
            "text_id": "test-text-id-3",
            "start_pos": 1,
            "end_pos": 3,
            "content": "孟子",
            "type": "entity",
            "tag": "person"
        }
        
        response = client.put(f"/api/v1/annotations/{annotation_id}", json=update_payload)
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == annotation_id
        assert data["content"] == "孟子"
        assert data["start_pos"] == 1
        assert data["end_pos"] == 3

    def test_delete_annotation(self, client):
        """测试删除标注"""
        # 先创建一个标注
        payload = {
            "text_id": "test-text-id-4",
            "start_pos": 0,
            "end_pos": 2,
            "content": "孔子",
            "type": "entity",
            "tag": "person"
        }
        
        response = client.post("/api/v1/annotations/", json=payload)
        assert response.status_code == 200
        data = response.json()
        annotation_id = data["id"]
        
        # 然后删除这个标注
        response = client.delete(f"/api/v1/annotations/{annotation_id}")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        
        # 验证标注已被删除
        response = client.get(f"/api/v1/annotations/test-text-id-4")
        assert response.status_code == 200
        data = response.json()
        # 标注列表应该为空
        assert isinstance(data, list)
        assert len(data) == 0