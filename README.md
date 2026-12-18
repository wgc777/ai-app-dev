# ai-app-dev

AI 应用开发练习仓库，2026-12 起。方向：LLM API → RAG → Agent → 评测与部署。

## 环境

- Python 3.12.10（`.venv` 已建好，不要用系统的 3.13）
- 依赖见 `requirements.txt`

## 启动

```powershell
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --port 8000
```

打开 http://127.0.0.1:8000/docs 看接口文档。

## 命令行多轮聊天（W1）

双击根目录 `chat.cmd`，或在已激活环境的终端里：

```powershell
python scripts/chat_cli.py
```

输入内容回车发送，`exit` / `quit` / `Ctrl+C` 退出。历史自动累积，只保留最近 20 轮。

## 配密钥

复制 `.env.example` 为 `.env`，填入 Key。`.env` 已在 `.gitignore` 中，不会被提交。

## 目录

```
app/
  main.py         FastAPI 入口
  config.py       读取环境变量
  llm.py          模型调用封装
scripts/
  smoke_test.py   冒烟测试：确认 Key 能用
```
