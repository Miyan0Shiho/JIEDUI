"""
iAnctChinese 后端测试配置文件
2025-1-15 23:12:41 [Trae] 创建测试配置文件
"""

import sys
import os
from pathlib import Path

# 将项目根目录添加到Python路径中
project_root = Path(__file__).resolve().parents[2]
backend_path = project_root / "backend"
sys.path.insert(0, str(backend_path))

import pytest
from fastapi.testclient import TestClient

# 导入应用
from app.main import app


@pytest.fixture(scope="session")
def client():
    """创建测试客户端"""
    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="function")
def clean_db():
    """清理测试数据库"""
    # 在每个测试函数开始前执行
    yield
    # 在每个测试函数结束后执行清理
    pass