# -*- coding: utf-8 -*-
"""第 4 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

import diagram as dg

OUT = dg.root() / "books" / "beginner" / "images" / "ch04"
NL = "\n"


def tile(ax, x, y, w, h, fill="#DCE7F5", edge=dg.LINE, rotate=0.0):
    patch = Rectangle((x - w / 2, y - h / 2), w, h, facecolor=fill, edgecolor=edge,
                      lw=0.8, zorder=3)
    t = plt.matplotlib.transforms.Affine2D().rotate_deg_around(x, y, rotate) + ax.transData
    patch.set_transform(t)
    ax.add_patch(patch)


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 7.4)

    tile(ax, 50, 90, 9, 9)
    dg.text(ax, 50, 79, "测试输入", size=8.6, color=dg.GREY, bbox=True)

    cols = (
        (13, dg.BLUE, dg.BLUE_BG, "变换预测", "四种旋转", "需要对旋转敏感"),
        (37, dg.ORANGE, dg.ORANGE_BG, "遮蔽重建", "遮住一块再补全", "补全难度要适中"),
        (62, dg.GREEN, dg.GREEN_BG, "扰动一致", "两次增强输出一致", "有退化解风险"),
        (87, dg.PURPLE, dg.PURPLE_BG, "置信伪标签", "高置信预测当标签", "误差会不断累积"),
    )
    for x, color, bg, title, glyph, cond in cols:
        dg.arrow(ax, (50, 84), (x, 68), color=dg.LINE, lw=0.9)
        dg.box(ax, x, 56, 21, 16, "", fc=bg, ec=color, radius=1.4)
        dg.text(ax, x, 61, title, size=9.2, color=color, bold=True)
        dg.text(ax, x, 52, glyph, size=8.2, color=dg.INK)
        dg.text(ax, x, 26, cond, size=8.4, color=dg.INK)

    dg.text(ax, 50, 40, "四类目标都带前提条件，条件不成立时梯度就是噪声", size=8.4,
            color=dg.GREY, style="italic")

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
