from typing import Optional, Any
from datetime import datetime
from pathlib import Path
import sqlite3
from sqlmodel import SQLModel, Field, create_engine, Session, select, delete  # type: ignore
from sqlalchemy import Column, String, CheckConstraint, text, ForeignKey, event, MetaData  


_ROOT = Path(__file__).parent
_data = _ROOT / "data"
_data.mkdir(parents=True, exist_ok=True)
(_data / "sqlite").mkdir(parents=True, exist_ok=True)
(_data / "text").mkdir(parents=True, exist_ok=True)



# 创建独立的metadata
_sqlMetadata = MetaData()

# 创建独立的SQLModel基类
class _Model(SQLModel):
    metadata = _sqlMetadata

class Chapter(_Model, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(index=True, max_length=200)
    createdAt: datetime = Field(default_factory=datetime.now)
    updatedAt: datetime = Field(default_factory=datetime.now)
    content: Optional[str] = Field(default=None)
    summary: Optional[str] = Field(default=None)

    @staticmethod
    def getById(chapterId: int) -> Optional["Chapter"]:
        with Session(_engine) as session:
            statement = select(Chapter).where(Chapter.id == chapterId)
            result = session.exec(statement).first()
            return result
    
    @staticmethod
    def getByTitle(title: str) -> Optional["Chapter"]:
        with Session(_engine) as session:
            statement = select(Chapter).where(Chapter.title == title)
            result = session.exec(statement).first()
            return result

    @staticmethod
    def addChapter(title: str, content: str) -> "Chapter":
        with Session(_engine) as session:
            chapter = Chapter(title=title, content=content)
            session.add(chapter)
            session.commit()
            session.refresh(chapter)
            return chapter

class Character(_Model, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True, max_length=100)
    description: Optional[str] = Field(default=None)
    createdAt: datetime = Field(default_factory=datetime.now)
    updatedAt: datetime = Field(default_factory=datetime.now)

class PlotSetup(_Model, table=True):
    """ 伏笔记录 """
    id: Optional[int] = Field(default=None, primary_key=True)
    createdAt: datetime = Field(default_factory=datetime.now)
    updatedAt: datetime = Field(default_factory=datetime.now)
    settedAt: int = Field(index=True, foreign_key="chapter.id")  # 章节ID
    content: str = Field()
    isResolved: bool = Field(default=False)  # 是否已解开
    needResolveBy: Optional[int] = Field(default=None, foreign_key="chapter.id")  # 章节ID

# 连接 SQLite 数据库
_sqlite_file = _data / "sqlite" / "novel.db"
_sqlite_file.parent.mkdir(parents=True, exist_ok=True)
_sqlite_url = f"sqlite:///{_sqlite_file.absolute().as_posix()}"
_engine = create_engine(
    _sqlite_url,
    connect_args={"check_same_thread": False},
    isolation_level="SERIALIZABLE"  # SQLite支持的隔离级别，提供最高的事务隔离
)


@event.listens_for(_engine, "connect")
def _sqlitePragma(dbapi_connection: sqlite3.Connection, connection_record: Any):  # type: ignore
    cursor = dbapi_connection.cursor()
    # 仅保留【必选核心配置】，剔除冗余调试和进阶配置，简洁高效
    cursor.execute("PRAGMA foreign_keys = ON")    # 外键检查（保障数据完整性）
    cursor.execute("PRAGMA journal_mode = WAL")   # 多进程并发核心（1写+多读）
    cursor.execute("PRAGMA busy_timeout = 5000")  # 锁定等待5秒（自动化解简单冲突，无需手动重试）
    cursor.close()


# 创建表
_sqlMetadata.create_all(_engine)