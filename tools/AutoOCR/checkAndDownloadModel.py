import paddle
from paddleocr import PaddleOCRVL

# 1. 验证Paddle环境
print(f"PaddlePaddle版本：{paddle.__version__}")
gpu_available = paddle.device.is_compiled_with_cuda()
print(f"GPU加速是否启用：{gpu_available}")

# 2. 正确初始化PaddleOCR-VL（无无效参数，适配CPU/GPU）
try:
    ocr = PaddleOCRVL(
        device="gpu:0" if gpu_available else "cpu",  # 自动适配设备
        use_doc_orientation_classify=True,  # 文档方向校正
        use_doc_unwarping=True,            # 透视/倾斜校正
        use_layout_detection=True          # 版面分析
    )
    print("PaddleOCR-VL 初始化成功！")
except Exception as e:
    print(f"初始化异常：{e}")
    # 极简兜底初始化（仅保留核心功能，确保能运行）
    ocr = PaddleOCRVL(
        device="cpu",  # 强制CPU模式，避免GPU相关问题
        use_layout_detection=True
    )
    print("PaddleOCR-VL（CPU极简模式）初始化成功！")