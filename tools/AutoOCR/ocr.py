from paddleocr import PaddleOCRVL, PaddleOCR
import paddle
from pathlib import Path

ROOT = Path(__file__).parent

gpu_available = paddle.device.is_compiled_with_cuda()

# try:
#     ocr = PaddleOCRVL(
#         device="gpu:0" if gpu_available else "cpu",  # 自动适配设备
#         use_doc_orientation_classify=True,  # 文档方向校正
#         use_doc_unwarping=True,            # 透视/倾斜校正
#         use_layout_detection=True          # 版面分析
#     )
#     print("PaddleOCR-VL 初始化成功！")
# except Exception as e:
#     print(f"初始化异常：{e}")
#     # 极简兜底初始化（仅保留核心功能，确保能运行）
#     ocr = PaddleOCRVL(
#         device="cpu",  # 强制CPU模式，避免GPU相关问题
#         use_layout_detection=True
#     )
#     print("PaddleOCR-VL（CPU极简模式）初始化成功！")

ocr = PaddleOCR(
    device="gpu:0" if gpu_available else "cpu",  # 自动适配设备
    lang="ch",  # 使用的语言
)


# imgDir = ROOT / "data/imgs" / "0.mp4"
# mdDir = ROOT / "data/md" / "0.mp4"
# for img in imgDir.glob("*.png"):
#     output = ocr.predict(img.as_posix())
#     for res in output:
#         # res.save_to_json(save_path="output")  # type: ignore
#         res.save_to_markdown(save_path="output")  # type: ignore


# output = ocr.predict((ROOT / "math.png").as_posix())
# output = ocr.predict("/home/dudu/code/NovelWrite/tools/AutoOCR/data/imgs/0.mp4/1.png")
# for res in output:
#     # res.print()
#     res.save_to_json(save_path="output")  # type: ignore
#     res.save_to_markdown(save_path="output")  # type: ignore

output = ocr.predict((ROOT / "101.png").as_posix())
for res in output:
    res.save_to_json(save_path="output")  # type: ignore
    res.save_to_markdown(save_path="output")  # type: ignore