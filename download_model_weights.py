#!/usr/bin/env python3
"""
下载Qwen3-0.6B模型权重文件的脚本
"""

import os
import sys
from pathlib import Path
import requests
from tqdm import tqdm

def download_file(url, filename, chunk_size=8192):
    """下载单个文件，支持断点续传"""
    print(f"正在下载 {filename}...")
    
    # 获取文件大小
    head_response = requests.head(url)
    head_response.raise_for_status()
    total_size = int(head_response.headers.get('content-length', 0))
    
    # 检查本地已下载的文件大小
    first_byte = 0
    if os.path.exists(filename):
        first_byte = os.path.getsize(filename)
    
    # 如果文件已完全下载，跳过
    if first_byte >= total_size:
        print(f"{filename} 已存在且完整，跳过下载")
        return
    
    # 设置Range请求头以支持断点续传
    headers = {"Range": f"bytes={first_byte}-"} if first_byte else {}
    
    response = requests.get(url, headers=headers, stream=True)
    response.raise_for_status()
    
    # 以追加模式打开文件（如果支持断点续传）
    mode = 'ab' if first_byte else 'wb'
    
    with open(filename, mode) as f:
        downloaded = first_byte
        with tqdm(
            total=total_size,
            initial=first_byte,
            unit='B',
            unit_scale=True,
            desc=os.path.basename(filename)
        ) as pbar:
            for data in response.iter_content(chunk_size=chunk_size):
                f.write(data)
                downloaded += len(data)
                pbar.update(len(data))
    
    print(f"{filename} 下载完成!")

def download_qwen_model_weights():
    """下载Qwen3-0.6B模型权重文件"""
    # 定义模型保存路径
    model_dir = Path(__file__).resolve().parent / "backend" / "model" / "qwen3-0.6b"
    model_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"模型权重将下载到: {model_dir}")
    
    # 尝试下载model.safetensors，如果不存在则下载pytorch_model.bin
    files = [
        ("model.safetensors", "https://hf-mirror.com/Qwen/Qwen3-0.6B/resolve/main/model.safetensors"),
        ("pytorch_model.bin", "https://hf-mirror.com/Qwen/Qwen3-0.6B/resolve/main/pytorch_model.bin")
    ]
    
    downloaded = False
    for filename, url in files:
        try:
            filepath = model_dir / filename
            download_file(url, filepath)
            downloaded = True
            break
        except Exception as e:
            print(f"下载 {filename} 失败: {e}")
            continue
    
    if not downloaded:
        print("所有模型权重文件下载失败")
        return False
    
    print("模型权重文件下载完成!")
    return True

if __name__ == "__main__":
    success = download_qwen_model_weights()
    sys.exit(0 if success else 1)