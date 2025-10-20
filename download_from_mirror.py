#!/usr/bin/env python3
"""
直接从hf-mirror下载Qwen3-0.6B模型文件的脚本
"""

import os
import sys
from pathlib import Path
import requests
from tqdm import tqdm

def download_file(url, filename):
    """下载单个文件"""
    print(f"正在下载 {filename}...")
    response = requests.get(url, stream=True)
    response.raise_for_status()
    
    total_size = int(response.headers.get('content-length', 0))
    block_size = 1024
    
    with open(filename, 'wb') as f:
        for data in tqdm(response.iter_content(block_size), total=total_size//block_size, unit='KB'):
            f.write(data)
    print(f"{filename} 下载完成!")

def download_qwen_model_weights():
    """下载Qwen3-0.6B模型权重文件"""
    # 定义模型保存路径
    model_dir = Path(__file__).resolve().parent / "backend" / "model" / "qwen3-0.6b"
    model_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"模型将下载到: {model_dir}")
    
    # 模型文件列表
    files = [
        "config.json",
        "generation_config.json",
        "tokenizer_config.json",
        "vocab.json",
        "merges.txt",
        "README.md",
        "LICENSE",
        ".gitattributes"
    ]
    
    base_url = "https://hf-mirror.com/Qwen/Qwen3-0.6B/resolve/main/"
    
    try:
        # 下载配置和tokenizer文件
        for file in files:
            url = base_url + file
            filename = model_dir / file
            download_file(url, filename)
        
        print("所有配置文件下载完成!")
        print("注意: 模型权重文件(pytorch_model.bin或model.safetensors)较大，需要单独下载。")
        return True
    except Exception as e:
        print(f"下载失败: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = download_qwen_model_from_mirror()
    sys.exit(0 if success else 1)