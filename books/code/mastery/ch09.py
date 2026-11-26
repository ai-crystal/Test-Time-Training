# -*- coding: utf-8 -*-
"""精通篇第 9 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch09"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 8.0)

    # 图块网格
    dg.text(ax, 16, 90, "图块序列", size=8.6, color=dg.GREY)
    for r in range(3):
        for c in range(3):
            dg.box(ax, 9 + c * 7, 78 - r * 7, 5.6, 5.6, "", fc=dg.BLUE_BG,
                   ec=dg.BLUE, radius=0.6)

    dg.box(ax, 46, 70, 24, 22, NL.join(["二维分块", "每块一次更新"]),
           fc=dg.GREEN_BG, ec=dg.GREEN, tc=dg.GREEN, size=8.8)
    dg.arrow(ax, (26, 74), (33.6, 70), color=dg.GREY, lw=1.0)

    dg.box(ax, 46, 36, 24, 16, NL.join(["内层卷积模型", "f(W)"]),
           fc=dg.PURPLE_BG, ec=dg.PURPLE, tc=dg.PURPLE, size=8.8)
    dg.arrow(ax, (46, 58.6), (46, 44.4), color=dg.GREEN, lw=1.0)

    dg.box(ax, 82, 60, 18, 14, "输出特征", fc="white", ec=dg.LINE, size=8.8)
    dg.arrow(ax, (58.4, 58), (72.6, 60), color=dg.GREY, lw=1.0)
    dg.box(ax, 82, 34, 18, 12, "写回快权重", fc=dg.ORANGE_BG, ec=dg.ORANGE,
           tc=dg.ORANGE, size=8.4)
    dg.arrow(ax, (58.4, 33), (72.6, 34), color=dg.ORANGE, lw=1.0, rad=-0.1,
             label="残差", lsize=7.8, loff=(0, 4.2))

    dg.text(ax, 46, 14, "块内并行，块间串行；块边界处可加重叠以保持邻域连续", size=8.2,
            color=dg.GREY)

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
