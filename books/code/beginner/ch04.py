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


def fig02() -> None:
    fig, ax = dg.canvas(13.0, 7.4)

    dg.box(ax, 50, 93, 30, 9, "预测", fc="white", ec=dg.GREY, tc=dg.INK, size=8.6)
    dg.box(ax, 50, 79, 40, 10, "主任务头（冻结）", fc="white", ec=dg.GREY, size=8.6)
    dg.box(ax, 50, 62, 54, 13, "共享表征", fc=dg.PURPLE_BG, ec=dg.PURPLE,
           tc=dg.PURPLE, size=9.2, bold=True)
    dg.box(ax, 50, 14, 34, 10, "测试输入 x", fc="white", ec=dg.GREY, size=8.6)

    cols = (
        (16, dg.BLUE, dg.BLUE_BG, "变换预测"),
        (38, dg.ORANGE, dg.ORANGE_BG, "遮蔽重建"),
        (60, dg.GREEN, dg.GREEN_BG, "扰动一致"),
        (82, dg.RED, dg.RED_BG, "伪标签"),
    )
    for x, c, bg, name in cols:
        dg.box(ax, x, 41, 19, 13, name, fc=bg, ec=c, tc=c, size=8.6, bold=True)
        dg.arrow(ax, (x, 47.5), (x, 55.5), color=c, lw=0.9)
        rad = 0.14 if x < 50 else -0.14
        dg.arrow(ax, (50, 19), (x, 32), color=dg.LINE, lw=0.9, rad=rad, shrink=0.5)

    dg.arrow(ax, (50, 68.5), (50, 74), color=dg.GREY, lw=0.9)
    dg.arrow(ax, (50, 84), (50, 88.5), color=dg.GREY, lw=0.9)

    # 旁路：目标只改低层统计量，梯度绕开语义部分
    dg.line(ax, (82, 47.5), (93, 47.5), color=dg.RED, lw=0.9, ls=(0, (4, 2.5)))
    dg.line(ax, (93, 47.5), (93, 79), color=dg.RED, lw=0.9, ls=(0, (4, 2.5)))
    dg.arrow(ax, (93, 79), (70.5, 79), color=dg.RED, lw=0.9, ls=(0, (4, 2.5)))
    dg.text(ax, 88.5, 62, "旁路", size=7.6, color=dg.RED, rotate=90)

    dg.text(ax, 50, 4, "梯度必须经过共享表征，才可能迁移到主任务", size=7.8, color=dg.INK)

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
