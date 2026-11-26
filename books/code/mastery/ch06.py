# -*- coding: utf-8 -*-
"""精通篇第 6 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch06"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 8.0)

    dg.box(ax, 12, 50, 20, 22, NL.join(["开始适应", "θ0"]), fc=dg.BLUE_BG,
           ec=dg.BLUE, tc=dg.BLUE, size=9.0, bold=True)

    # 上路
    dg.box(ax, 45, 78, 26, 14, "多步更新后落到退化解", fc="white", ec=dg.ORANGE,
           tc=dg.ORANGE, size=8.4)
    dg.box(ax, 45, 60, 26, 11, "预测压成 one-hot", fc=dg.ORANGE_BG,
           ec=dg.ORANGE, tc=dg.ORANGE, size=8.4)
    dg.arrow(ax, (22.4, 58), (31.6, 75), color=dg.ORANGE, lw=1.0)
    dg.arrow(ax, (45, 70.6), (45, 65.9), color=dg.ORANGE, lw=0.9)

    # 下路
    dg.box(ax, 45, 40, 26, 14, "小批统计量噪声", fc="white", ec=dg.RED, tc=dg.RED,
           size=8.4)
    dg.box(ax, 45, 24, 26, 11, "特征被逐层扭曲", fc=dg.RED_BG, ec=dg.RED,
           tc=dg.RED, size=8.4)
    dg.arrow(ax, (22.4, 42), (31.6, 40), color=dg.RED, lw=1.0)
    dg.arrow(ax, (45, 32.6), (45, 29.9), color=dg.RED, lw=0.9)

    dg.box(ax, 82, 50, 20, 18, "性能崩溃", fc=dg.RED_BG, ec=dg.RED, tc=dg.RED,
           size=9.4, bold=True)
    dg.arrow(ax, (58.4, 58), (71.6, 54), color=dg.ORANGE, lw=1.0)
    dg.arrow(ax, (58.4, 34), (71.6, 46), color=dg.RED, lw=1.0)

    dg.text(ax, 45, 8, "两条路径入口不同，终点相同", size=8.4, color=dg.GREY,
            style="italic")

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
