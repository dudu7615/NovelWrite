import yaml
import enum
from typing import TypedDict, cast
from dataclasses import dataclass
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam

from modules import Paths


@dataclass
class _ApiConfig:
    base_url: str
    api_key: str
    model: str
    thinking: str | None = None


class RoleType(enum.Enum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"


class Message(TypedDict):
    role: RoleType | str
    content: str


_configPath = Paths.config / "ApiConfig.yaml"
_configData = yaml.safe_load(_configPath.read_text(encoding="utf-8"))
_apiConfigs: dict[str, _ApiConfig] = {
    key: _ApiConfig(**value) for key, value in _configData.items()
}

_apiConfig = _apiConfigs["Qwen3-Max"]
_apiConfig = _apiConfigs["GLM-4.7-Flash"]

client = OpenAI(
    api_key=_apiConfig.api_key,
    base_url=_apiConfig.base_url,
)


def createChatCompletion(messages: list[Message]) -> str:
    reply = ""
    formatted_messages = cast(
        list[ChatCompletionMessageParam],
        [
            {
                "role": (
                    message["role"].value
                    if isinstance(message["role"], RoleType)
                    else message["role"]
                ),
                "content": message["content"],
            }
            for message in messages
        ],
    )
    response = client.chat.completions.create(
        model=_apiConfig.model,
        messages=formatted_messages,
        stream=False,
        top_p=0.8,
        temperature=0.7,
        extra_body=(
            {"thinking": _apiConfig.thinking} if _apiConfig.thinking is not None else {}
        ),
    )
    reply = response.choices[0].message.content or ""

    return reply


if __name__ == "__main__":
    messages: list[Message] = [
        {"role": RoleType.SYSTEM, "content": "你是一个乐于助人的助手。"},
        {"role": RoleType.USER, "content": "你好，介绍一下你自己吧！"},
    ]
    reply = createChatCompletion(messages)
    print("AI 回复:", reply)
