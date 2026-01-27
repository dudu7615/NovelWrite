from typing import Optional, Any
from datetime import datetime
from pathlib import Path
from loguru import logger
from dataclasses import dataclass
import typer
import re

from Sql import Chapter, Character, PlotSetup

ROOT = Path(__file__).parent
data = ROOT / "data"
data.mkdir(parents=True, exist_ok=True)
(data / "sqlite").mkdir(parents=True, exist_ok=True)
(data / "text").mkdir(parents=True, exist_ok=True)

app = typer.Typer(help="带多子命令的极简工具")

@dataclass
class ChapterData:
    title: str
    content: str

def parseChapters(text: str, chapterMark: str) -> ChapterData:
    # 删除首行\n或\r
    while text.startswith("\n") or text.startswith("\r"):
        text = text[1:]

    title = re.search(chapterMark, text)
    if title:
        title = title.group()
    else:
        title = "未命名章节"
    return ChapterData(title=title, content=text)

@app.command()
def solveBookFile(
    file: Path = typer.Argument(help="书籍文件路径"),
    splitMark: str = typer.Option("----------------------------------------", help="章节分割标记， `<re>` 表示正则切分"),
    chapterMark: str = typer.Option(r"第.+章 .*", help="章节标题正则表达式")
):
    input = Path(file)
    if not input.exists():
        logger.error(f"输入文件不存在: {input}")

    logger.info(f"处理书籍文件: {input}")

    text = input.read_text(encoding="utf-8")
    chapters = text.split(splitMark)
    chapterDatas = [parseChapters(chapter, chapterMark) for chapter in chapters]
    logger.info(f"解析到 {len(chapterDatas)} 章节")
    for chapterData in chapterDatas:
        existingChapter = Chapter.getByTitle(chapterData.title)
        if existingChapter and chapterData.title != "未命名章节":
            logger.info(f"章节已存在，跳过: {chapterData.title}")
            continue
        chapter = Chapter.addChapter(chapterData.title, chapterData.content)
        logger.info(f"添加章节: {chapter.title} (ID: {chapter.id})")


if __name__ == "__main__":
    app()
