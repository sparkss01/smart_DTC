
# 项目名称（例如：FastAPI 汽车维修助手）

简短的介绍：这是一个基于 FastAPI 的汽车维修问答 API，调用 AI 模型生成故障码和建议。

## ✨ 特性

- 🚀 基于 FastAPI 的高性能异步接口
- 🤖 集成自定义 AI 问答模块（`common.myai`）
- 📄 支持结构化请求与响应（Pydantic 模型）
- 🔁 自动生成交互式 API 文档（`/docs`）

## 📦 安装

1. **克隆仓库**

   ```bash
   git clone https://github.com/yourname/project.git
   cd project
创建并激活虚拟环境

bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
# 或 venv\Scripts\activate  # Windows
安装依赖

bash
pip install -r requirements.txt
🚀 使用方法

启动服务

bash
uvicorn main:app --reload
访问 API 文档
打开浏览器： http://127.0.0.1:8000/docs
发送请求示例（/chat 接口）

bash
curl -X POST http://127.0.0.1:8000/chat \
     -H "Content-Type: application/json" \
     -d '{"question": "启动后有异响"}'
📚 API 概览

方法	路径	说明
GET	/	健康检查
POST	/chat	发送汽车故障问题，返回故障码和建议
请求体示例（/chat）

json
{
  "question": "发动机抖动"
}
响应示例

json
{
  "question": "发动机抖动",
  "answer": "P0300：随机/多缸失火检测……"
}
🛠️ 技术栈

Python 3.11+
FastAPI
Pydantic
Uvicorn
自定义 common.myai 模块
🤝 贡献

欢迎提交 Issue 或 Pull Request。

Fork 本仓库
新建特性分支 (git checkout -b feature/xxx)
提交更改 (git commit -m 'Add xxx')
推送分支 (git push origin feature/xxx)
提交 Pull Request