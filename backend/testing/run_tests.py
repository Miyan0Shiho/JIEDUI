"""
iAnctChinese 测试运行脚本
2025-1-15 23:12:41 [Trae] 创建测试运行脚本
"""

import os
import sys
import subprocess
from pathlib import Path


def run_backend_tests():
    """运行后端测试"""
    print("开始运行后端测试...")
    
    # 获取项目路径
    project_root = Path(__file__).resolve().parents[2]
    backend_test_path = project_root / "backend" / "testing"
    
    # 切换到后端测试目录
    os.chdir(backend_test_path)
    
    # 运行pytest
    try:
        result = subprocess.run([
            sys.executable, "-m", "pytest", 
            "-v",  # 详细输出
            "--tb=short",  # 简洁的回溯信息
            "-x",  # 遇到第一个失败就停止
            "."  # 当前目录
        ], check=True, capture_output=True, text=True)
        
        print("后端测试运行成功!")
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print("后端测试运行失败:")
        print(e.stdout)
        print(e.stderr)
        return False


def run_flutter_tests():
    """运行Flutter测试"""
    print("开始运行Flutter测试...")
    
    # 获取项目路径
    project_root = Path(__file__).resolve().parents[2]
    
    # 切换到项目根目录
    os.chdir(project_root)
    
    # 运行Flutter测试
    try:
        result = subprocess.run([
            "flutter", "test"
        ], check=True, capture_output=True, text=True)
        
        print("Flutter测试运行成功!")
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print("Flutter测试运行失败:")
        print(e.stdout)
        print(e.stderr)
        return False


def main():
    """主函数"""
    print("iAnctChinese 测试运行器")
    print("=" * 30)
    
    # 运行后端测试
    backend_success = run_backend_tests()
    
    print("\n" + "=" * 30)
    
    # 运行Flutter测试
    flutter_success = run_flutter_tests()
    
    print("\n" + "=" * 30)
    print("测试运行完成:")
    print(f"后端测试: {'通过' if backend_success else '失败'}")
    print(f"Flutter测试: {'通过' if flutter_success else '失败'}")
    
    # 如果有任何测试失败，返回非零退出码
    if not backend_success or not flutter_success:
        sys.exit(1)


if __name__ == "__main__":
    main()