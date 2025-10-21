"""
iAnctChinese 自动标注服务
"""

import logging
import uuid
from datetime import datetime
from typing import List, Dict, Any, Optional

import ollama

from schemas.auto_annotation import AutoAnnotation, AutoAnnotationCreate, AutoAnnotationUpdate
from core.config import settings

logger = logging.getLogger(__name__)


class AutoAnnotationService:
    """自动标注服务类"""

    def __init__(self):
        self._client = None
        self._ensure_client()

    def _ensure_client(self):
        """确保Ollama客户端可用"""
        try:
            self._client = ollama
        except ImportError as exc:
            raise RuntimeError(
                "AutoAnnotationService 需要 ollama 库，请先安装：pip install ollama"
            ) from exc

    def create_auto_annotation(self, auto_annotation_create: AutoAnnotationCreate) -> AutoAnnotation:
        """创建自动标注记录"""
        annotation_id = str(uuid.uuid4())
        now = datetime.now()
        return AutoAnnotation(
            id=annotation_id,
            text_id=auto_annotation_create.text_id,
            content=auto_annotation_create.content,
            annotations=auto_annotation_create.annotations,
            method=auto_annotation_create.method,
            confidence=auto_annotation_create.confidence,
            created_at=now,
            updated_at=now,
        )

    def update_auto_annotation(
        self, annotation_id: str, auto_annotation_update: AutoAnnotationUpdate
    ) -> AutoAnnotation:
        """更新自动标注记录"""
        now = datetime.now()
        # 这里应该从数据库中获取原始记录，但为了简化示例，我们创建一个新记录
        return AutoAnnotation(
            id=annotation_id,
            text_id="",
            content="",
            annotations=auto_annotation_update.annotations or [],
            method=auto_annotation_update.method or "ollama",
            confidence=auto_annotation_update.confidence or 0.0,
            created_at=now,
            updated_at=now,
        )

    def perform_auto_annotation(self, text: str) -> List[Dict[str, Any]]:
        """
        使用Ollama大模型执行自动标注
        """
        if not text:
            raise ValueError("Text cannot be empty")

        # 构建提示词
        prompt = (
            """系统指令：
你是一个古汉语实体识别和词性标注专家，熟悉《诗经》《论语》《左传》等先秦、汉代语料，能够依据古汉语词典和音韵学规则进行精准标注。

任务说明：
请对下面的古汉语句子进行分词和标注。请以列表形式返回结果，每行包含一个词的标注信息，格式如下：
词语位置: 词语内容 | 主要标签

标注说明：
- 词语位置：格式为"起始位置-结束位置"（从0开始计数）
- 词语内容：词语的实际内容
- 主要标签：为每个词选择最恰当的一个标签，不要为一个词提供多个标签
  * 词性标签：名词、动词、形容词、副词、数词、量词、代词、介词、连词、助词、叹词、拟声词
  * 实体标签：人物、地名、时间、官职、器物、典籍、事件、朝代、制度、学派、思想、疾病、植物、动物、天象、地理、建筑、货币、度量衡、亲属关系、社会关系、子嗣关系、任职关系

示例输出：
0-2: 孔子 | 人物
3-4: 在 | 介词
5-6: 鲁国 | 地名
7-8: 讲学 | 动词

规则提示：
- 每行只包含一个词语的标注信息
- 每个词只能有一个主要标签
- 只返回标注结果，不要添加任何解释或说明文字
- 按照词语在句子中的顺序排列

输入文本：
"""
            f"{text}"
        )

        try:
            # 调用Ollama模型
            response = self._client.chat(
                model="qwen3:0.6b",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                options={
                    "temperature": 0.7,
                    "max_tokens": 512,
                    "top_p": 0.9,
                    "repeat_penalty": 1.05
                },
                stream=False
            )
            
            # 记录Ollama的原始返回内容
            generated = response["message"]["content"].strip() if response else ""
            logger.info(f"Ollama原始返回内容: {generated}")
            
            # 解析新的输出格式
            annotations_data = []
            try:
                lines = generated.strip().split('\n')
                for line in lines:
                    if ':' in line and '|' in line:
                        # 解析格式: "0-2: 孔子 | 人物"
                        position_part, tag = map(str.strip, line.split('|'))
                        position_range, content = map(str.strip, position_part.split(':'))
                        start, end = map(int, position_range.split('-'))
                        
                        # 确定标签类型（词性或实体）
                        pos_tags = {"名词", "动词", "形容词", "副词", "数词", "量词", "代词", "介词", "连词", "助词", "叹词", "拟声词"}
                        type_part = "POS" if tag in pos_tags else "NER"
                        
                        annotation = {
                            "start": start,
                            "end": end,
                            "content": content,
                            "type": type_part,
                            "tag": tag
                        }
                        annotations_data.append(annotation)
                
                logger.info(f"成功解析Ollama返回的标注结果，共{len(annotations_data)}个标注")
            except Exception as e:
                logger.warning(f"解析Ollama返回内容时出错，回退至空结果。错误类型: {type(e).__name__}, 错误详情: {str(e)}")
                logger.warning(f"Ollama原始返回内容: {generated}")
                annotations_data = []
            
            return annotations_data
        except Exception as e:
            logger.error(f"Ollama自动标注调用失败: {str(e)}")
            # 出错时返回空结果
            return []


# 全局实例
_auto_annotation_service: Optional[AutoAnnotationService] = None


def get_auto_annotation_service() -> AutoAnnotationService:
    global _auto_annotation_service
    if _auto_annotation_service is None:
        _auto_annotation_service = AutoAnnotationService()
    return _auto_annotation_service