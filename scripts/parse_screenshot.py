#!/usr/bin/env python3
"""
辅助 OCR 解析脚本（可选）。
Comate 自身具备视觉能力，可直接读图解析；本脚本作为兜底，
在需要批量/无人值守场景下使用。
用法：python parse_screenshot.py <screenshot_path> <board_type>
"""
import sys
import json
from pathlib import Path


def main():
    if len(sys.argv) != 3:
        print("用法: python parse_screenshot.py <screenshot_path> <board_type>")
        print("示例: python parse_screenshot.py data/daily/raw/2026-06-09_top50.png top50")
        sys.exit(1)

    screenshot = Path(sys.argv[1])
    board_type = sys.argv[2]

    if not screenshot.exists():
        print(f"❌ 截图不存在: {screenshot}")
        sys.exit(1)

    if board_type not in ["top50", "soaring", "new"]:
        print(f"❌ 榜单类型必须是 top50/soaring/new")
        sys.exit(1)

    print(f"""
📸 待解析截图: {screenshot}
📋 榜单类型: {board_type}

⚠️  本脚本是占位实现。

推荐做法（无需脚本）：
  直接在 Comate 对话中说"解析截图 {screenshot}"，
  Comate 会用视觉能力读图，输出结构化 JSON。

如果你需要批量/无人值守解析，请告诉我，
我会接入 OCR 引擎（如 PaddleOCR + 自训练模型）做完整实现。
""")


if __name__ == "__main__":
    main()
