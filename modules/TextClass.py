import textwrap
from typing import Any

class _TextsMate(type):
    def __new__(cls, name: str, bases: tuple[type], namespace: dict[str, Any]) -> type:
        for key, value in namespace.items():
            if isinstance(value, str):
                # 1. dedent：移除公共前导空白；2. strip：移除首尾空行/空格
                namespace[key] = textwrap.dedent(value).strip()
        return super().__new__(cls, name, bases, namespace)

class Texts(metaclass=_TextsMate): ...
      