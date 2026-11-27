# -*- coding: utf-8 -*-
"""第 7 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

import diagram as dg

OUT = dg.root() / "books" / "beginner" / "images" / "ch07"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 7.6)

    # 序列
    dg.text(ax, 11, 82, "输入序列", size=8.4, color=dg.GREY)
    for i in range(3):
        y = 68 - i * 14
        ax.add_patch(Rectangle((4, y - 5.5), 13, 11, facecolor=dg.BLUE_BG,
                               edgecolor=dg.BLUE, lw=0.8, zorder=3))
        dg.text(ax, 10.5, y, "x" + str(i + 1), size=8.4, color=dg.BLUE)
        dg.arrow(ax, (17.5, y), (27.5, 61.5), color=dg.LINE, lw=0.8)

    dg.box(ax, 40, 62, 22, 17, NL.join(["内层模型", "f(W)"]), fc=dg.PURPLE_BG,
           ec=dg.PURPLE, tc=dg.PURPLE, size=9.2, bold=True)
    dg.box(ax, 72, 62, 15, 12, "输出 z", fc="white", ec=dg.LINE, size=9.0)
    dg.arrow(ax, (51.2, 62), (64.2, 62), color=dg.GREY, lw=1.1, label="读",
             lsize=8.6, loff=(0, 3.6))

    dg.box(ax, 72, 24, 20, 12, NL.join(["重建式损失", "ℓ(f, x)"]),
           fc=dg.ORANGE_BG, ec=dg.ORANGE, tc=dg.ORANGE, size=8.6)
    dg.arrow(ax, (72, 55.6), (72, 30.6), color=dg.ORANGE, lw=1.0)

    dg.box(ax, 40, 24, 20, 12, NL.join(["更新快速权重", "W ← W − η g"]),
           fc=dg.GREEN_BG, ec=dg.GREEN, tc=dg.GREEN, size=8.6)
    dg.arrow(ax, (61.8, 24), (50.2, 24), color=dg.GREEN, lw=1.0)
    dg.arrow(ax, (40, 30.4), (40, 53.2), color=dg.GREEN, lw=1.1,
             ls=(0, (4, 2.5)), label="写", lsize=8.6, loff=(-3.4, 0))

    dg.text(ax, 40, 8, "快速权重就是这一层的记忆，随 token 逐个更新", size=8.4,
            color=dg.GREY)

    dg.save(fig, OUT / "fig01.png")




def fig02() -> None:
    """线性注意力与 TTT 层的计算图对照。"""
    fig, ax = dg.canvas(13.0, 7.8)

    dg.text(ax, 4, 94, "线性注意力", size=9.6, color=dg.BLUE, bold=True, ha="left")
    dg.text(ax, 55, 94, "TTT 层", size=9.6, color=dg.PURPLE, bold=True, ha="left")

    # 左列
    dg.box(ax, 25, 82, 24, 9, "键值 K, V", fc=dg.BLUE_BG, ec=dg.BLUE, size=9.0)
    dg.arrow(ax, (25, 77.2), (25, 68.6), color=dg.BLUE, lw=1.0)
    dg.box(ax, 25, 62, 30, 11, NL.join(["W = K^T V", "一次矩阵乘"]),
           fc="white", ec=dg.BLUE, tc=dg.BLUE, size=8.8)
    dg.arrow(ax, (25, 56.2), (25, 47.6), color=dg.BLUE, lw=1.0)
    dg.box(ax, 25, 41, 26, 11, NL.join(["O = Q W", "查表"]),
           fc="white", ec=dg.BLUE, tc=dg.BLUE, size=8.8)

    # 右列
    dg.box(ax, 76, 82, 24, 9, "键值 K, V", fc=dg.PURPLE_BG, ec=dg.PURPLE, size=9.0)
    dg.arrow(ax, (76, 77.2), (76, 68.6), color=dg.PURPLE, lw=1.0)
    dg.box(ax, 76, 62, 34, 11, NL.join(["g = grad L(fW(K), V)", "W ← W − η g"]),
           fc="white", ec=dg.PURPLE, tc=dg.PURPLE, size=8.6)
    dg.arrow(ax, (76, 56.2), (76, 47.6), color=dg.PURPLE, lw=1.0)
    dg.box(ax, 76, 41, 30, 11, NL.join(["O = fW(Q)", "前向，不再更新"]),
           fc="white", ec=dg.PURPLE, tc=dg.PURPLE, size=8.6)

    dg.line(ax, (48.5, 92), (48.5, 36), color="#E2E8F0", lw=0.8, ls=(0, (4, 3)))
    dg.text(ax, 25, 27, "W 是键值的瞬时外积和", size=8.6, color=dg.GREY)
    dg.text(ax, 76, 27, "W 是内层模型训练后的参数", size=8.6, color=dg.GREY)
    dg.text(ax, 76, 21, "每块重复一次，更新后的 W 传给下一块", size=8.4, color=dg.GREY)
    dg.text(ax, 50, 12, "两条通路形状相同，中间那一步的算子不同", size=8.6,
            color=dg.GREY, style="italic")

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
