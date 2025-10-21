"""
iAnctChinese 后端应用入口文件
基于 FastAPI 框架实现
"""

import sys
from pathlib import Path

# 将项目根目录添加到Python路径中
project_root = Path(__file__).resolve().parent
sys.path.insert(0, str(project_root))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.v1 import annotation, segmentation, text, knowledge_graph, auto_annotation

app = FastAPI(
    title="iAnctChinese API",
    description="基于大语言模型的古汉语自动标注平台 API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(text.router, prefix="/api/v1", tags=["text"])
app.include_router(segmentation.router, prefix="/api/v1", tags=["segmentation"])
app.include_router(annotation.router, prefix="/api/v1", tags=["annotation"])
app.include_router(knowledge_graph.router, prefix="/api/v1", tags=["knowledge-graph"])
app.include_router(auto_annotation.router, prefix="/api/v1", tags=["auto-annotation"])


@app.get("/")
async def root():
    return {"message": "Welcome to iAnctChinese API"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    import os

    # 从环境变量获取主机和端口配置，默认值为0.0.0.0:8000
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))

    uvicorn.run(app, host=host, port=port)
