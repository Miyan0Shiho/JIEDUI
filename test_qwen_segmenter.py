#!/usr/bin/env python3
"""
测试QwenSegmenter是否能正常工作
"""

import sys
import os
from pathlib import Path

# 添加项目路径到Python路径
project_root = Path(__file__).resolve().parent
backend_path = project_root / "backend" / "app"
sys.path.insert(0, str(backend_path))

from services.segmentation_service import QwenSegmenter

def test_qwen_segmenter():
    """测试QwenSegmenter"""
    print("正在初始化QwenSegmenter...")
    
    # 设置模型路径
    model_path = project_root / "backend" / "model" / "qwen3-0.6b"
    print(f"模型路径: {model_path}")
    print(f"路径是否存在: {model_path.exists()}")
    
    try:
        # 创建QwenSegmenter实例
        segmenter = QwenSegmenter(model_path=str(model_path))
        print("QwenSegmenter初始化成功")
        
        # 测试分词
        test_text = "学而时习之"
        print(f"测试文本: {test_text}")
        
        result = segmenter.segment(test_text)
        print(f"分词结果: {result}")
        
        return True
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_qwen_segmenter()
    if success:
        print("\n测试成功!")
    else:
        print("\n测试失败!")
    sys.exit(0 if success else 1)