"""
测试基类模块
提供通用的测试功能和设置

2025-1-15 23:12:41 [Trae] 创建测试基类模块
"""

import unittest
from typing import Dict, Any


class BaseTestCase(unittest.TestCase):
    """测试基类"""
    
    def setUp(self) -> None:
        """测试前准备"""
        super().setUp()
        # 可以在这里添加通用的测试设置
        
    def tearDown(self) -> None:
        """测试后清理"""
        # 可以在这里添加通用的测试清理
        super().tearDown()
        
    def assert_dict_contains(self, subset: Dict[str, Any], superset: Dict[str, Any]) -> None:
        """
        断言字典包含子集
        
        Args:
            subset: 子集字典
            superset: 超集字典
        """
        for key, value in subset.items():
            self.assertIn(key, superset)
            self.assertEqual(value, superset[key])
            
    def assert_response_format(self, response: Dict[str, Any]) -> None:
        """
        断言响应格式
        
        Args:
            response: 响应数据
        """
        # 检查响应是否包含必要的字段
        self.assertIn("success", response)
        self.assertIsInstance(response["success"], bool)
        
        # 如果成功，应该包含data字段
        if response["success"]:
            self.assertIn("data", response)
        else:
            # 如果失败，应该包含error字段
            self.assertIn("error", response)