from loguru import logger
from PIL import Image
import imagehash
from pathlib import Path
import sys, os



imageDir = Path(__file__).parent / "data" / "imgs" / sys.argv[1]  # 你的图片文件夹
threshold = 5           # 阈值：哈希值汉明距离。数值越小，要求越严格。
                        # 一般 5-10 之间表示非常相似，0 表示完全相同。

def getFileList(imageDir: Path) -> list[Path]:
    imgs: list[Path] = [img for img in imageDir.iterdir()]
    # 0-10000
    imgs.sort(key=lambda x: int(x.name.split(".")[0]))
    return imgs

