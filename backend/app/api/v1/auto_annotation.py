"""
iAnctChinese 自动标注 API
"""

from typing import List
from fastapi import APIRouter, HTTPException, Body

from schemas.auto_annotation import AutoAnnotation, AutoAnnotationCreate, AutoAnnotationUpdate
from services.auto_annotation_service import get_auto_annotation_service
from services.knowledge_graph_service import KnowledgeGraphService
from schemas.knowledge_graph import NodeCreate

router = APIRouter()

# 模拟数据库存储
auto_annotations_db = {}
auto_annotation_service = get_auto_annotation_service()
knowledge_graph_service = KnowledgeGraphService()


@router.post("/auto-annotation/", response_model=AutoAnnotation)
async def create_auto_annotation(auto_annotation: AutoAnnotationCreate):
    """
    创建自动标注记录
    """
    try:
        created_auto_annotation = auto_annotation_service.create_auto_annotation(auto_annotation)
        auto_annotations_db[created_auto_annotation.id] = created_auto_annotation
        return created_auto_annotation
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/auto-annotation/perform", response_model=AutoAnnotation)
async def perform_auto_annotation(
    text_id: str = Body(...),
    text: str = Body(...),
):
    """
    执行AI自动标注
    """
    try:
        # 执行自动标注
        annotations = auto_annotation_service.perform_auto_annotation(text)
        
        # 创建自动标注记录
        auto_annotation_create = AutoAnnotationCreate(
            text_id=text_id,
            content=text,
            annotations=annotations,
            method="ollama",
            confidence=0.9 if annotations else 0.0
        )
        
        created_auto_annotation = auto_annotation_service.create_auto_annotation(auto_annotation_create)
        auto_annotations_db[created_auto_annotation.id] = created_auto_annotation
        
        # 自动创建知识图谱节点
        for annotation in annotations:
            # 根据标注类型确定节点标签
            label = "Entity"
            if annotation.get("type") == "NER":
                label = annotation.get("tag", "Entity")
            elif annotation.get("type") == "POS":
                label = annotation.get("tag", "Term")
            
            # 创建节点
            node_create = NodeCreate(
                name=annotation.get("content", ""),
                label=label,
                properties={
                    "type": annotation.get("type", ""),
                    "tag": annotation.get("tag", ""),
                    "start": annotation.get("start", 0),
                    "end": annotation.get("end", 0),
                }
            )
            try:
                knowledge_graph_service.create_node(node_create)
            except Exception as e:
                # 记录错误但不中断流程
                print(f"创建知识图谱节点失败: {e}")
        
        return created_auto_annotation
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/auto-annotation/{text_id}", response_model=List[AutoAnnotation])
async def read_auto_annotations(text_id: str):
    """
    获取指定文本的自动标注结果
    """
    try:
        return [ann for ann in auto_annotations_db.values() if ann.text_id == text_id]
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.put("/auto-annotation/{annotation_id}", response_model=AutoAnnotation)
async def update_auto_annotation(annotation_id: str, auto_annotation: AutoAnnotationUpdate):
    """
    更新自动标注结果
    """
    try:
        if annotation_id not in auto_annotations_db:
            raise HTTPException(status_code=404, detail="Auto annotation not found")
        updated_auto_annotation = auto_annotation_service.update_auto_annotation(
            annotation_id, auto_annotation
        )
        auto_annotations_db[annotation_id] = updated_auto_annotation
        return updated_auto_annotation
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.delete("/auto-annotation/{annotation_id}")
async def delete_auto_annotation(annotation_id: str):
    """
    删除自动标注记录
    """
    try:
        if annotation_id not in auto_annotations_db:
            raise HTTPException(status_code=404, detail="Auto annotation not found")
        del auto_annotations_db[annotation_id]
        return {"message": "Auto annotation deleted successfully"}
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc