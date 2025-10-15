"""
iAnctChinese 后端应用入口文件
基于 FastAPI 框架实现
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1 import text, segmentation, annotation

# 创建 FastAPI 应用实例
app = FastAPI(
    title="iAnctChinese API",
    description="基于大语言模型的古汉语自动标注平台 API",
    version="1.0.0"
)

# 配置 CORS 中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该指定具体的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册 API 路由
app.include_router(text.router, prefix="/api/v1", tags=["text"])
app.include_router(segmentation.router, prefix="/api/v1", tags=["segmentation"])
app.include_router(annotation.router, prefix="/api/v1", tags=["annotation"])

@app.get("/")
async def root():
    """
    根路径，返回欢迎信息
    """
    return {"message": "Welcome to iAnctChinese API"}

@app.get("/health")
async def health_check():
    """
    健康检查端点
    """
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)