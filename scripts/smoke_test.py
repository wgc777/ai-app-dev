r"""冒烟测试：验证 .env 里的 Key 能不能真的调通。

用法：
    .\.venv\Scripts\python.exe scripts\smoke_test.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.config import active_provider  # noqa: E402
from app.llm import chat  # noqa: E402


def main() -> int:
    provider = active_provider()
    print(f"当前 provider: {provider}")
    if provider == "none":
        print("没有读到任何 API Key。请在项目根目录创建 .env 并填入 DEEPSEEK_API_KEY。")
        return 1

    print("正在请求模型……")
    reply = chat("用一句话说明什么是 RAG，不超过 40 字。")
    print(f"模型回复：{reply}")
    print("调用成功。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
