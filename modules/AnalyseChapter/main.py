from modules.Logger import logger
from modules.Sql import Chapter

from .Ai import createChatCompletion, Message, RoleType
from . import Promats


def main():
    chapters = Chapter.getAllChapters()
    logger.info(f"获取到 {len(chapters)} 章节进行分析")
    for chapter in chapters:
        messages: list[Message] = [
            {
                "role": RoleType.SYSTEM,
                "content": Promats.System.analyseChapter,
            },
            {
                "role": RoleType.USER,
                "content": chapter.content or "",
            },
        ]
        analysis = createChatCompletion(messages)
        logger.info(f"章节 {chapter.id} 分析结果：{analysis}")
        Chapter.updateChapter(chapter.id, summary=analysis)


if __name__ == "__main__":
    main()
