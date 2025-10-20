#!/usr/bin/env python3
"""
调试QwenSegmenter初始化问题
"""

import sys
import os
from pathlib import Path

# 添加项目路径到Python路径
project_root = Path(__file__).resolve().parent
backend_path = project_root / "backend" / "app"
sys.path.insert(0, str(backend_path))

def test_qwen_segmenter_initialization():
    """测试QwenSegmenter初始化"""
    print("正在测试QwenSegmenter初始化...")
    
    # 设置模型路径
    model_path = project_root / "backend" / "model" / "qwen3-0.6b"
    print(f"模型路径: {model_path}")
    print(f"路径是否存在: {model_path.exists()}")
    
    if not model_path.exists():
        print("错误: 模型路径不存在!")
        return False
    
    # 检查必要的文件是否存在
    required_files = [
        "config.json",
        "model.safetensors",
        "tokenizer_config.json",
        "vocab.json"
    ]
    
    for file in required_files:
        file_path = model_path / file
        print(f"检查文件 {file}: {file_path.exists()}")
        if not file_path.exists():
            print(f"错误: 缺少必要的模型文件 {file}")
            return False
    
    try:
        # 导入必要的模块
        print("正在导入transformers模块...")
        from transformers import AutoModelForCausalLM, AutoTokenizer
        print("transformers模块导入成功")
        
        # 尝试加载模型和分词器
        print("正在加载模型和分词器...")
        tokenizer = AutoTokenizer.from_pretrained(str(model_path))
        print("分词器加载成功")
        
        model = AutoModelForCausalLM.from_pretrained(str(model_path))
        print("模型加载成功")
        
        print("QwenSegmenter初始化测试成功!")
        return True
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_get_qwen_segmenter():
    """测试获取Qwen分词器"""
    print("\n正在测试get_qwen_segmenter函数...")
    
    try:
        from services.segmentation_service import get_qwen_segmenter
        print("正在调用get_qwen_segmenter()...")
        segmenter = get_qwen_segmenter()
        print("get_qwen_segmenter()调用成功")
        print(f"分词器类型: {type(segmenter)}")
        return True
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("开始调试QwenSegmenter初始化问题...")
    print("=" * 50)
    
    success1 = test_qwen_segmenter_initialization()
    success2 = test_get_qwen_segmenter()
    
    if success1 and success2:
        print("\n所有测试通过!")
    else:
        print("\n测试失败!")
    
    sys.exit(0 if (success1 and success2) else 1)