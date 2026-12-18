"""模型调用封装：默认 DeepSeek，没配则回落百炼，都没有就返回 mock。"""

from typing import Iterator

from openai import OpenAI

from .config import get_settings

MOCK_REPLY = "（当前未配置 API Key，这是 mock 回复。填好 .env 后会自动切换成真实模型。）"
DEFAULT_SYSTEM = "你是一个简洁、准确的中文助手。"

Message = dict[str, str]


def _client_and_model() -> tuple[OpenAI | None, str]:
    s = get_settings()
    if s.deepseek_api_key:
        return OpenAI(api_key=s.deepseek_api_key, base_url=s.deepseek_base_url), s.deepseek_model
    if s.dashscope_api_key:
        return OpenAI(api_key=s.dashscope_api_key, base_url=s.dashscope_base_url), s.dashscope_model
    return None, ""


def chat_messages(messages: list[Message], temperature: float = 0.7) -> str:
    """发一整串对话消息，返回模型的回复文本。

    messages 形如 [{"role": "system"|"user"|"assistant", "content": "..."}]。
    多轮对话就是把历史消息全部带上，模型本身不记忆。
    """
    client, model = _client_and_model()
    if client is None:
        return MOCK_REPLY
    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
    )
    return resp.choices[0].message.content or ""


def chat(prompt: str, system: str = DEFAULT_SYSTEM) -> str:
    return chat_messages(
        [
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ]
    )


def chat_stream(prompt: str, system: str = DEFAULT_SYSTEM) -> Iterator[str]:
    client, model = _client_and_model()
    if client is None:
        yield MOCK_REPLY
        return
    stream = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt},
        ],
        temperature=0.7,
        stream=True,
    )
    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            yield delta
