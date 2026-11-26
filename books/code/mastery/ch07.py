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


if __name__ == "__main__":
    fig01()
