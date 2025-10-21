#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试自动标注服务的新提示词格式和解析逻辑
"""

import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from backend.app.services.auto_annotation_service import AutoAnnotationService

def test_auto_annotation():
    """测试自动标注功能"""
    # 创建服务实例
    service = AutoAnnotationService()
    
    # 测试文本
    test_text = "孔子在鲁国讲学"
    
    print(f"测试文本: {test_text}")
    print("开始自动标注...")
    
    try:
        # 执行自动标注
        results = service.perform_auto_annotation(test_text)
        
        print(f"标注结果: {results}")
        print(f"共找到 {len(results)} 个标注")
        
        # 验证结果格式
        for i, annotation in enumerate(results):
            print(f"标注 {i+1}:")
            print(f"  位置: {annotation['start']}-{annotation['end']}")
            print(f"  内容: {annotation['content']}")
            print(f"  类型: {annotation['type']}")
            print(f"  标签: {annotation['tag']}")
            
        print("测试完成!")
        return True
        
    except Exception as e:
        print(f"测试出错: {e}")
        return False

if __name__ == "__main__":
    test_auto_annotation()