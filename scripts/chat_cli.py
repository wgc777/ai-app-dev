"""W1 产出：命令行多轮聊天（非流式）。

在项目根目录、已激活 .venv 的终端里运行：

    python scripts/chat_cli.py

输入内容回车发送；输入 exit / quit / q 或按 Ctrl+C 退出。

多轮对话的原理：模型本身不记事，每一轮都要把之前所有消息重新发一遍，
所以这里用 messages 列表累积历史。
"""

import sys
from pathlib import Path

# 允许用 `python scripts/chat_cli.py` 直接运行（把项目根目录加进模块搜索路径）
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.config import active_provider  # noqa: E402
from app.llm import DEFAULT_SYSTEM, chat_messages  # noqa: E402

MAX_TURNS = 20  # 只保留最近 20 轮，防止上下文无限膨胀、越聊越贵


def main() -> None:
    if active_provider() == "none":
        print("[提示] 没读到 API Key，回复会是 mock。检查项目根目录的 .env。\n")

    messages: list[dict[str, str]] = [{"role": "system", "content": DEFAULT_SYSTEM}]
    print("多轮聊天已就绪。输入 exit 退出。\n")

    while True:
        try:
            user_input = input("你: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n再见。")
            return

        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit", "q"}:
            print("再见。")
            return

        messages.append({"role": "user", "content": user_input})

        try:
            reply = chat_messages(messages)
        except Exception as exc:  # 网络、额度、Key 出错都不该让程序崩掉
            messages.pop()  # 撤回这条用户消息，免得污染下一轮上下文
            print(f"[出错] {type(exc).__name__}: {exc}\n")
            continue

        messages.append({"role": "assistant", "content": reply})
        print(f"AI: {reply}\n")

        # 裁剪历史：保留 system + 最近 MAX_TURNS 轮（每轮 user + assistant 两条）
        if len(messages) > 1 + MAX_TURNS * 2:
            messages = [messages[0]] + messages[-MAX_TURNS * 2 :]


if __name__ == "__main__":
    main()