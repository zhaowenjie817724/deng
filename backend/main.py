"""
FastAPI Hello World 服务
启动命令：uvicorn backend.main:app --reload
"""

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "无影灯系统 - 后端服务"}


@app.get("/ping")
async def ping():
    return {"msg": "pong"}


@app.get("/health")
async def health():
    return {"status": "ok"}
