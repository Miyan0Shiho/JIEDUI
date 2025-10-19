"""
测试工具模块
提供各种测试辅助功能

2025-1-15 23:12:41 [Trae] 创建测试工具模块
"""

import json
import os
from typing import Dict, Any


class TestUtils:
    """测试工具类"""
    
    @staticmethod
    def load_test_data(filename: str) -> Dict[str, Any]:
        """
        加载测试数据
        
        Args:
            filename: 测试数据文件名
            
        Returns:
            测试数据字典
        """
        try:
            # 获取当前文件所在目录
            current_dir = os.path.dirname(os.path.abspath(__file__))
            # 构建测试数据文件路径
            data_file_path = os.path.join(current_dir, 'test_data', filename)
            
            # 读取测试数据文件
            with open(data_file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"测试数据文件 {filename} 未找到")
        except json.JSONDecodeError:
            raise ValueError(f"测试数据文件 {filename} 格式错误")
    
    @staticmethod
    def create_temp_text(title: str, content: str) -> Dict[str, str]:
        """
        创建临时文本数据
        
        Args:
            title: 文本标题
            content: 文本内容
            
        Returns:
            文本数据字典
        """
        return {
            "title": title,
            "content": content
        }
    
    @staticmethod
    def assert_response_success(response_data: Dict[str, Any]) -> None:
        """
        断言响应成功
        
        Args:
            response_data: 响应数据
        """
        assert "error" not in response_data, f"响应包含错误: {response_data.get('error')}"
        assert response_data.get("success", False), "响应未标记为成功"