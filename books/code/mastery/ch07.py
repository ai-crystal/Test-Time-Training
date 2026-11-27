# -*- coding: utf-8 -*-
"""精通篇第 7 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch07"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 8.0)

    y1, y2 = 74, 34
    dg.box(ax, 13, y1, 15, 12, "键 k", fc=dg.BLUE_BG, ec=dg.BLUE, tc=dg.BLUE,
           size=8.8)
    dg.box(ax, 39, y1, 17, 12, "读：W·k", fc=dg.PURPLE_BG, ec=dg.PURPLE,
           tc=dg.PURPLE, size=8.8)
    dg.box(ax, 65, y1, 15, 12, "输出 z", fc="white", ec=dg.LINE, size=8.8)

    dg.arrow(ax, (20.7, y1), (30.4, y1), color=dg.GREY, lw=1.0)
    dg.arrow(ax, (47.7, y1), (57.4, y1), color=dg.PURPLE, lw=1.0, label="读",
             lsize=8.2, loff=(0, 4.2))

    dg.box(ax, 13, y2, 15, 12, "值 v", fc="white", ec=dg.LINE, size=8.8)
    dg.box(ax, 39, y2, 17, 12, "残差 v − Wk", fc=dg.ORANGE_BG, ec=dg.ORANGE,
           tc=dg.ORANGE, size=8.2)
    dg.box(ax, 65, y2, 17, 12, "写回 W", fc=dg.GREEN_BG, ec=dg.GREEN,
           tc=dg.GREEN, size=8.8)

    dg.arrow(ax, (20.7, y2), (30.4, y2), color=dg.GREY, lw=1.0)
    dg.arrow(ax, (47.7, y2), (56.4, y2), color=dg.GREEN, lw=1.0)

    # 读 → 残差
    dg.arrow(ax, (39, y1 - 6.2), (39, y2 + 6.2), color=dg.ORANGE, lw=1.0,
             ls=(0, (3, 2.5)), label="预测", lsize=7.8, loff=(5.5, 0))

    # 写回 → 读
    dg.arrow(ax, (65, y2 + 6.4), (39, y1 - 6.4), color=dg.GREEN, lw=1.0,
             rad=0.28, ls=(0, (4, 2.5)))
    dg.text(ax, 52, 47, "更新后的权重", size=7.8, color=dg.GREEN, bbox=True)

    dg.text(ax, 50, 12, "读是矩阵乘，写是秩一外积，两者都是 d×d 规模", size=8.4,
            color=dg.GREY)

    dg.save(fig, OUT / "fig01.png")


def fig02() -> None:
    """分块并行：状态遍串行，输出遍并行。"""
    fig, ax = dg.canvas(13.0, 8.2)

    yc = 78
    xs = [19, 48.5, 78]
    w, h = 18, 13

    dg.text(ax, 3, 93, "第一遍  沿块串行推进状态", size=8.8, color=dg.GREY,
            ha="left")

    dg.text(ax, 5.5, yc, "W0", size=9.2, color=dg.INK)
    dg.arrow(ax, (7.8, yc), (10, yc), color=dg.GREY, lw=1.0)

    for i, x in enumerate(xs, 1):
        dg.box(ax, x, yc, w, h, "块 %d" % i + NL + "b 路梯度并行",
               fc=dg.BLUE_BG, ec=dg.BLUE, tc=dg.BLUE, size=8.4)

    dg.arrow(ax, (xs[0] + w / 2, yc), (xs[1] - w / 2, yc), color=dg.GREEN,
             lw=1.0, label="W1", lsize=8.2, loff=(0, 5.2))
    dg.arrow(ax, (xs[1] + w / 2, yc), (xs[2] - w / 2, yc), color=dg.GREEN,
             lw=1.0, label="W2", lsize=8.2, loff=(0, 5.2))
    dg.arrow(ax, (xs[2] + w / 2, yc), (xs[2] + w / 2 + 4.5, yc),
             color=dg.GREEN, lw=1.0)
    dg.text(ax, 93.5, yc, "W3", size=9.2, color=dg.INK)

    # 串行括注
    dg.line(ax, (xs[0] - 4.5, 68), (xs[2] + 4.5, 68), color=dg.LINE)
    dg.line(ax, (xs[0] - 4.5, 68), (xs[0] - 4.5, 71), color=dg.LINE)
    dg.line(ax, (xs[2] + 4.5, 68), (xs[2] + 4.5, 71), color=dg.LINE)
    dg.text(ax, 48.5, 62.5, "串行深度 T/b，每个块边界传一次状态", size=8.2,
            color=dg.GREY)

    # 第二遍
    dg.box(ax, 48.5, 39, 82, 15,
           "第二遍  所有块同时读出" + NL + "块内用下三角掩码的一次矩阵乘",
           fc=dg.PURPLE_BG, ec=dg.PURPLE, tc=dg.PURPLE, size=8.4)
    dg.arrow(ax, (48.5, 55.5), (48.5, 47), color=dg.PURPLE, lw=1.0)
    dg.text(ax, 50.5, 51.5, "权重全部就位之后", size=8.0, color=dg.PURPLE,
            ha="left", bbox=True)

    dg.text(ax, 48.5, 27, "并行宽度 b，串行台阶 T/b；块越大，台阶越少", size=8.2,
            color=dg.GREY)

    dg.arrow(ax, (10, 15), (92, 15), color=dg.GREY, lw=1.0)
    dg.text(ax, 88, 9.5, "时间", size=8.4, color=dg.GREY)

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
