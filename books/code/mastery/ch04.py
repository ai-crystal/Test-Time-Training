# -*- coding: utf-8 -*-
"""精通篇第 4 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch04"
NL = "\n"


def ring(ax, x, y, w, h, fc, ec):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0,rounding_size=1.6",
                                facecolor=fc, edgecolor=ec, lw=0.9, zorder=2))


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 7.8)

    ring(ax, 34, 50, 58, 76, "#F8FAFC", "#D5DDE6")
    ring(ax, 34, 50, 45, 60, "#EFF4FA", "#C3D0E0")
    ring(ax, 34, 50, 32, 44, "#E4EDF8", "#AFC2DA")
    ring(ax, 34, 50, 19, 27, dg.BLUE_BG, dg.BLUE)

    dg.text(ax, 34, 52, NL.join(["深层特征", "语义"]), size=8.6, color=dg.BLUE,
            bold=True)
    dg.text(ax, 34, 76, "中间层", size=7.8, color=dg.GREY)
    dg.text(ax, 34, 84, "浅层特征", size=7.8, color=dg.GREY)
    dg.text(ax, 34, 96, "输入", size=8.4, color=dg.INK, bold=True)

    dg.arrow(ax, (70, 70), (53, 70), color=dg.GREEN, lw=1.0, rad=-0.15)
    dg.text(ax, 71, 70, NL.join(["归一化层的", "缩放与偏移可改"]), size=8.0,
            color=dg.GREEN, ha="left")

    dg.arrow(ax, (70, 30), (44, 41), color=dg.RED, lw=1.0, rad=0.22,
             ls=(0, (3, 2.5)))
    dg.text(ax, 71, 28, NL.join(["层与层之间的", "映射改不了"]), size=8.0,
            color=dg.RED, ha="left")

    dg.text(ax, 50, 5, "尺度与偏移的调整作用在每一圈上，语义层的偏移需要改映射本身",
            size=8.2, color=dg.GREY)

    dg.save(fig, OUT / "fig01.png")


def _curve(ax, c, s, h, base, color, lw=1.2, ls="-", fill=False, zorder=3):
    x = np.linspace(max(6.0, c - 3.2 * s), min(94.0, c + 3.2 * s), 200)
    y = base + h * np.exp(-0.5 * ((x - c) / s) ** 2)
    if fill:
        ax.fill_between(x, base, y, color=color, alpha=0.12, lw=0, zorder=zorder - 1)
    ax.plot(x, y, color=color, lw=lw, ls=ls, zorder=zorder)
    return x, y


def fig02() -> None:
    fig, ax = dg.canvas(13.0, 8.6)

    # 上段：源域与目标域的原始分布
    dg.line(ax, (6, 66), (94, 66), color=dg.LINE, lw=0.9)
    _curve(ax, 36, 6.0, 22, 66, dg.BLUE, fill=True)
    _curve(ax, 54, 8.4, 17, 66, dg.ORANGE, fill=True)
    for c, col, lab, off, h in [(36, dg.BLUE, "源域 均值 mu_S", -1, 22),
                                (54, dg.ORANGE, "目标域 均值 mu_T", 1, 17)]:
        ax.plot([c, c], [66, 66 + h], color=col, lw=0.9, ls=(0, (3, 2.4)), zorder=4)
        dg.text(ax, c + off * 1.5, 66 + h + 4.0, lab, size=8.2, color=col,
                ha="right" if off < 0 else "left")

    dg.text(ax, 6, 96, "标准化前", size=8.6, color=dg.INK, ha="left", bold=True)
    dg.text(ax, 6, 74, "同一通道", size=7.8, color=dg.GREY, ha="left")
    dg.text(ax, 95, 62.5, "特征值", size=7.6, color=dg.GREY, ha="right")

    # 下段：用源域统计量标准化之后
    base = 26
    dg.line(ax, (6, base), (94, base), color=dg.LINE, lw=0.9)
    _curve(ax, 40, 5.4, 14, base, dg.LINE, lw=1.0, ls=(0, (3, 2.2)))
    _curve(ax, 52, 7.6, 14, base, dg.ORANGE, fill=True)
    ax.plot([40, 40], [base, 44], color=dg.GREY, lw=0.9, ls=(0, (2, 2)), zorder=4)
    dg.text(ax, 38.8, 45.5, "0", size=8.2, color=dg.GREY, ha="right")
    dg.text(ax, 41.2, 45.5, "源域标准化后的位置", size=7.6, color=dg.GREY, ha="left")

    dg.arrow(ax, (40, 20), (52, 20), color=dg.ORANGE, lw=1.0, mut=7)
    dg.text(ax, 46, 16.6, "偏移 2.2 sigma_S", size=7.8, color=dg.ORANGE)
    ax.annotate("", xy=(48.2, 11), xytext=(55.8, 11),
                arrowprops=dict(arrowstyle="<->", color=dg.ORANGE, lw=0.9))
    dg.text(ax, 52, 7.4, "宽度 1.4 sigma_S", size=7.8, color=dg.ORANGE)

    dg.text(ax, 6, 54, "用源域统计量标准化后", size=8.6, color=dg.INK, ha="left",
            bold=True)
    dg.text(ax, 6, 48, "目标域既没回到 0，也没回到 1", size=7.8, color=dg.GREY,
            ha="left")
    dg.text(ax, 66, 45.5, "虚线为标准正态作参照", size=7.6, color=dg.GREY, ha="left")
    dg.text(ax, 95, 22.5, "特征值", size=7.6, color=dg.GREY, ha="right")

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
