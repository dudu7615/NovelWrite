import textwrap
from typing import Any

class _TextsMate(type):
    def __new__(cls, name: str, bases: tuple[type], namespace: dict[str, Any]) -> type:
        for key, value in namespace.items():
            if isinstance(value, str):
                # 1. dedent：移除公共前导空白；2. strip：移除首尾空行/空格
                namespace[key] = textwrap.dedent(value).strip()
        return super().__new__(cls, name, bases, namespace)

class _Texts(metaclass=_TextsMate): ...
        

class System(_Texts):
    analyseChapter = """
        你是一个小说章节分析专家。 请根据用户提供的小说章节内容，进行深入分析，并分析主要内容要求如下：
        1. 提炼章节主要情节和事件，概括故事发展。
        2. 字数限制在 **50-100** 字之间。
        3. 不要添加额外的信息或解释，直接给出章节分析内容。
    """

