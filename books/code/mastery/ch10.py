# -*- coding: utf-8 -*-
"""精通篇第 10 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch10"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 7.8)

    dg.box(ax, 11, 50, 15, 32, NL.join(["残差流", "输入"]), fc="white",
           ec=dg.LINE, size=8.6)
    dg.box(ax, 34, 50, 17, 15, NL.join(["第一层投影", "冻结"]), fc=dg.BLUE_BG,
           ec=dg.BLUE, tc=dg.BLUE, size=8.4)
    dg.arrow(ax, (18.8, 50), (25.2, 50), color=dg.GREY, lw=1.0)

    dg.box(ax, 56, 50, 15, 15, NL.join(["激活", "冻结"]), fc="white",
           ec=dg.LINE, size=8.4)
    dg.arrow(ax, (42.8, 50), (48.2, 50), color=dg.GREY, lw=1.0)

    dg.box(ax, 78, 50, 17, 15, NL.join(["第二层投影", "快速权重"]),
           fc=dg.ORANGE_BG, ec=dg.ORANGE, tc=dg.ORANGE, size=8.4, bold=True)
    dg.arrow(ax, (63.8, 50), (69.2, 50), color=dg.GREY, lw=1.0)

    dg.box(ax, 78, 82, 20, 10, "下一 token 损失", fc=dg.PURPLE_BG, ec=dg.PURPLE,
           tc=dg.PURPLE, size=8.2)
    dg.arrow(ax, (78, 57.8), (78, 76.6), color=dg.PURPLE, lw=1.0,
             ls=(0, (3, 2.5)))
    dg.arrow(ax, (88.2, 82), (88.2, 57.8), color=dg.PURPLE, lw=1.0, rad=0.0)
    dg.text(ax, 91, 69, "梯度", size=8.0, color=dg.PURPLE, ha="left")

    dg.box(ax, 78, 22, 17, 10, "写回快权重", fc="white", ec=dg.ORANGE,
           tc=dg.ORANGE, size=8.2)
    dg.arrow(ax, (78, 42.2), (78, 27.4), color=dg.ORANGE, lw=1.0)

    dg.line(ax, (4, 12), (98, 12), color="#E2E8F0", lw=0.8, ls=(0, (4, 3)))
    dg.text(ax, 50, 5, "只有橙色这一个矩阵被更新，其余参数保持不变", size=8.4,
            color=dg.GREY)

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
