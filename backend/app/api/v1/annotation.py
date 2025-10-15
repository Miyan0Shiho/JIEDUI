"""
iAnctChinese 标注API
"""

from typing import List
from fastapi import APIRouter, HTTPException
from app.schemas.annotation import Annotation, AnnotationCreate, AnnotationUpdate
from app.services.annotation_service import AnnotationService

router = APIRouter()

# 模拟数据库存储
annotations_db = {}
annotation_service = AnnotationService()

@router.post("/annotations/", response_model=Annotation)
async def create_annotation(annotation: AnnotationCreate):
    """
    创建标注
    """
    try:
        created_annotation = annotation_service.create_annotation(annotation)
        annotations_db[created_annotation.id] = created_annotation
        return created_annotation
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/annotations/{text_id}", response_model=List[Annotation])
async def read_annotations(text_id: str):
    """
    获取标注结果
    """
    try:
        annotations = [ann for ann in annotations_db.values() if ann.text_id == text_id]
        return annotations
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/annotations/{annotation_id}", response_model=Annotation)
async def update_annotation(annotation_id: str, annotation: AnnotationUpdate):
    """
    更新标注
    """
    try:
        if annotation_id not in annotations_db:
            raise HTTPException(status_code=404, detail="Annotation not found")
        updated_annotation = annotation_service.update_annotation(annotation_id, annotation)
        annotations_db[annotation_id] = updated_annotation
        return updated_annotation
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/annotations/{annotation_id}")
async def delete_annotation(annotation_id: str):
    """
    删除标注
    """
    try:
        if annotation_id not in annotations_db:
            raise HTTPException(status_code=404, detail="Annotation not found")
        del annotations_db[annotation_id]
        return {"message": "Annotation deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))