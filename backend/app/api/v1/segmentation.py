"""
iAnctChinese 自动分词API
"""

from typing import List
from fastapi import APIRouter, HTTPException, Query, Body
from app.schemas.segment import Segment, SegmentCreate, SegmentUpdate
from app.services.segmentation_service import SegmentationService, RuleBasedSegmenter, JiebaSegmenter

router = APIRouter()

# 模拟数据库存储
segments_db = {}
segmentation_service = SegmentationService()

# 初始化分词器
rule_based_segmenter = RuleBasedSegmenter()
jieba_segmenter = JiebaSegmenter()

@router.post("/segmentation/", response_model=Segment)
async def create_segmentation(segment: SegmentCreate):
    """
    执行自动分词
    """
    try:
        # 根据方法选择分词器
        if segment.method == "rule_based":
            segments = rule_based_segmenter.segment(segment.text)
            segment.segments = segments
        elif segment.method == "jieba":
            segments = jieba_segmenter.segment(segment.text)
            segment.segments = segments
        elif not segment.segments:
            # 如果没有指定分词方法且没有提供分词结果，则默认使用jieba
            segments = jieba_segmenter.segment(segment.text)
            segment.segments = segments
        
        created_segment = segmentation_service.create_segmentation(segment)
        segments_db[created_segment.id] = created_segment
        return created_segment
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/segmentation/{text_id}", response_model=List[Segment])
async def read_segmentation(text_id: str):
    """
    获取分词结果
    """
    try:
        segments = [seg for seg in segments_db.values() if seg.text_id == text_id]
        return segments
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/segmentation/{segment_id}", response_model=Segment)
async def update_segmentation(segment_id: str, segment: SegmentUpdate):
    """
    更新分词结果
    """
    try:
        if segment_id not in segments_db:
            raise HTTPException(status_code=404, detail="Segmentation not found")
        updated_segment = segmentation_service.update_segmentation(segment_id, segment)
        segments_db[segment_id] = updated_segment
        return updated_segment
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/segmentation/auto/{text_id}", response_model=Segment)
async def auto_segmentation(
    text_id: str, 
    text: str = Body(..., media_type="text/plain"), 
    method: str = Query("jieba", description="分词方法: rule_based 或 jieba")
):
    """
    自动分词接口
    
    Args:
        text_id: 文本ID
        text: 待分词的文本（请求体）
        method: 分词方法
        
    Returns:
        分词结果
    """
    try:
        print(f"[DEBUG] Auto segmentation requested with method: {method}")
        # 根据方法选择分词器
        # 支持前端传递的"rule"值作为基于规则的分词方法
        if method == "rule_based" or method == "rule":
            print("[DEBUG] Using RuleBasedSegmenter")
            segments = rule_based_segmenter.segment(text)
            confidence = 0.8
            # 统一method值为"rule_based"
            method = "rule_based"
        elif method == "jieba":
            print("[DEBUG] Using JiebaSegmenter")
            segments = jieba_segmenter.segment(text)
            confidence = 0.95
        else:
            # 默认使用jieba
            print("[DEBUG] Using default JiebaSegmenter")
            segments = jieba_segmenter.segment(text)
            confidence = 0.95
            method = "jieba"
        
        # 创建分词对象
        segment_create = SegmentCreate(
            text_id=text_id,
            text=text,
            segments=segments,
            method=method,
            confidence=confidence
        )
        
        created_segment = segmentation_service.create_segmentation(segment_create)
        segments_db[created_segment.id] = created_segment
        return created_segment
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))