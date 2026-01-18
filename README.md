# 无影灯项目

## 项目简介
基于计算机视觉的智能调光系统，通过摄像头检测手部遮挡区域，自动调节对应LED灯盘的亮度，实现无影照明效果。

## 技术栈
- **视觉处理**: OpenCV + Python
- **后端服务**: FastAPI + WebSocket
- **前端看板**: HTML/JavaScript
- **硬件控制**: ESP32/树莓派 (串口/SPI通信)

## 项目结构
```
D:\wuyingdeng
├─ vision/           # OpenCV 相关代码（视频采集、遮挡检测、分区映射）
├─ control/          # 调光策略 & 虚拟灯盘（后面再接 ESP32）
├─ backend/          # FastAPI 后端（API、WebSocket、数据库）
├─ web/              # 前端看板（HTML/JS 或 Vue/React）
├─ configs/          # 配置文件（阈值、LED 分区、路径）
├─ scripts/          # 小工具脚本（测试、录制视频等）
├─ docs/             # 说明书、计划书、PPT 等文档
├─ tests/            # 单元测试、集成测试
├─ .gitignore
├─ requirements.txt
└─ README.md
```

## 开发环境配置

### 环境要求
- Python 3.10+
- Windows 10/11（开发阶段）/ Ubuntu 24.04（部署）

### 1. 克隆仓库
```bash
cd /d D:\
git clone https://github.com/zhaowenjie817724/deng.git wuyingdeng
cd wuyingdeng
```

### 2. 创建虚拟环境
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install --upgrade pip
```

### 3. 安装依赖
```bash
pip install -r requirements.txt
```

## 快速开始

### 运行摄像头 Demo
打开摄像头，实时显示画面和 FPS：
```bash
# 激活虚拟环境
.venv\Scripts\activate  # Windows

# 运行摄像头 Demo
python vision/camera_demo.py
```
- 按 `q` 退出

### 运行 FastAPI 后端
启动后端 API 服务：
```bash
# 激活虚拟环境
.venv\Scripts\activate  # Windows

# 启动 FastAPI 服务
uvicorn backend.main:app --reload
```
- 浏览器访问 http://127.0.0.1:8000
- 查看 API 文档：http://127.0.0.1:8000/docs
- 测试 ping 接口：http://127.0.0.1:8000/ping

## 开发计划
- **第 0 周**: 项目初始化，搭建基础框架
- **第 1-2 周**: 视觉算法开发（遮挡检测、分区映射）
- **第 3 周**: 虚拟灯盘与调光策略
- **第 4 周**: 后端服务与前端看板
- **第 5 周**: 集成测试与优化

## 注意事项
- 当前版本在 Windows + Python 环境开发
- 使用虚拟灯盘模拟硬件（待树莓派修复后迁移）
- 代码需保持跨平台兼容性，便于后续迁移到 Ubuntu 24.04

## 贡献指南
1. 创建功能分支
2. 提交代码前确保通过测试
3. 使用清晰的 commit message
4. 提交 Pull Request

## 许可证
待定

## 联系方式
- GitHub: https://github.com/zhaowenjie817724
