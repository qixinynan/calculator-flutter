#!/usr/bin/env python3
"""生成本项目原创的计算器应用图标，不使用其他应用的品牌或素材。"""

from pathlib import Path
from PIL import Image, ImageDraw


SIZE = 192
SCALE = 4


def box(*values):
    """将逻辑像素坐标转换成用于抗锯齿的高分辨率坐标。"""
    return tuple(round(value * SCALE) for value in values)


def main():
    """绘制圆角外壳、数字显示区和按键，缩小后保存无附加元数据的 PNG。"""
    image = Image.new("RGBA", (SIZE * SCALE, SIZE * SCALE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    # 深色圆角底板、浅色轮廓与独立的显示区。
    draw.rounded_rectangle(box(6, 6, 186, 186), 37 * SCALE, fill="#233145")
    draw.rounded_rectangle(box(42, 25, 150, 167), 21 * SCALE, fill="#DDE3EA")
    draw.rounded_rectangle(box(53, 37, 139, 75), 9 * SCALE, fill="#35485A")
    draw.rounded_rectangle(box(91, 54, 127, 60), 3 * SCALE, fill="#D4F0DC")

    # 九枚普通按键以及两枚独立的操作键，不用字形或品牌标识。
    for row in range(3):
        y = 87 + 22 * row
        for col in range(3):
            x = 54 + 22 * col
            draw.rounded_rectangle(box(x, y, x + 16, y + 16),
                                   4 * SCALE, fill="#6B7B8B")
    draw.rounded_rectangle(box(120, 87, 137, 103), 4 * SCALE, fill="#E3AE57")
    draw.rounded_rectangle(box(120, 109, 137, 147), 4 * SCALE, fill="#80BA9B")

    image.resize((SIZE, SIZE), Image.Resampling.LANCZOS).save(
        Path(__file__).with_name("icon.png"), format="PNG")


if __name__ == "__main__":
    main()
