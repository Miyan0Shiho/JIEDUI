"""
iAnctChinese 完整工作流程端到端测试
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

class TestFullWorkflow:
    """完整工作流程测试类"""
    
    def test_full_annotation_workflow(self):
        """测试完整的文本标注工作流程"""
        # 1. 创建文本
        text_data = {
            "title": "测试文本",
            "content": "苹果是一种水果，它含有丰富的维生素。"
        }
        create_text_response = client.post("/api/v1/texts/", json=text_data)
        assert create_text_response.status_code == 200
        text = create_text_response.json()
        text_id = text["id"]
        
        # 2. 获取自动分词结果
        segment_data = {
            "text_id": text_id,
            "segments": ["苹果", "是", "一种", "水果", "，", "它", "含有", "丰富", "的", "维生素", "。"]
        }
        create_segment_response = client.post("/api/v1/segmentations/", json=segment_data)
        assert create_segment_response.status_code == 200
        segmentation = create_segment_response.json()
        
        # 3. 创建标注
        annotation_data = {
            "text_id": text_id,
            "start_pos": 0,
            "end_pos": 2,
            "label": "entity",
            "content": "苹果"
        }
        create_annotation_response = client.post("/api/v1/annotations/", json=annotation_data)
        assert create_annotation_response.status_code == 200
        annotation = create_annotation_response.json()
        
        # 4. 获取知识图谱数据
        kg_response = client.get(f"/api/v1/kg/{text_id}")
        assert kg_response.status_code == 200
        kg_data = kg_response.json()
        
        # 5. 验证整个流程的数据一致性
        assert text["content"] == "苹果是一种水果，它含有丰富的维生素。"
        assert len(segmentation["segments"]) > 0
        assert annotation["text_id"] == text_id
        assert annotation["content"] == "苹果"
        assert isinstance(kg_data, dict)
        
    def test_multiple_texts_workflow(self):
        """测试多文本处理工作流程"""
        texts = [
            {
                "title": "文本1",
                "content": "苹果是一种水果。"
            },
            {
                "title": "文本2",
                "content": "香蕉也是一种水果。"
            }
        ]
        
        text_ids = []
        
        # 为每个文本执行完整流程
        for text_data in texts:
            # 创建文本
            create_text_response = client.post("/api/v1/texts/", json=text_data)
            assert create_text_response.status_code == 200
            text = create_text_response.json()
            text_id = text["id"]
            text_ids.append(text_id)
            
            # 创建分词
            segment_data = {
                "text_id": text_id,
                "segments": text_data["content"].split()  # 简单分词
            }
            create_segment_response = client.post("/api/v1/segmentations/", json=segment_data)
            assert create_segment_response.status_code == 200
            
            # 创建标注
            annotation_data = {
                "text_id": text_id,
                "start_pos": 0,
                "end_pos": 2,
                "label": "entity",
                "content": text_data["content"][:2]
            }
            create_annotation_response = client.post("/api/v1/annotations/", json=annotation_data)
            assert create_annotation_response.status_code == 200
        
        # 验证所有文本都已创建
        get_texts_response = client.get("/api/v1/texts/")
        assert get_texts_response.status_code == 200
        all_texts = get_texts_response.json()
        assert len(all_texts) >= len(texts)