# -*- coding: utf-8 -*-
"""精通篇第 8 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch08"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 8.4)

    ys = (78, 58, 38)

    # 左：每层一份记忆
    for i, y in enumerate(ys):
        dg.box(ax, 13, y, 18, 12, "层 " + str(i + 1), fc=dg.BLUE_BG, ec=dg.BLUE,
               tc=dg.BLUE, size=8.0)
        dg.box(ax, 26.5, y, 5, 7, "", fc=dg.PURPLE_BG, ec=dg.PURPLE, radius=0.6)
    dg.text(ax, 13, 24, "每层一份记忆", size=8.6, color=dg.BLUE, bold=True)
    dg.text(ax, 13, 14, "互不相通", size=8.0, color=dg.GREY)

    # 中：大块更新
    for i, y in enumerate(ys):
        dg.box(ax, 45, y, 18, 12, "层 " + str(i + 1), fc=dg.GREEN_BG, ec=dg.GREEN,
               tc=dg.GREEN, size=8.0)
        ax.add_patch(FancyBboxPatch((39, y - 4.5), 12, 6,
                                    boxstyle="round,pad=0,rounding_size=0.6",
                                    facecolor=dg.PURPLE_BG, edgecolor=dg.PURPLE,
                                    lw=0.9, zorder=3))
    dg.text(ax, 45, 24, "大块更新", size=8.6, color=dg.GREEN, bold=True)
    dg.text(ax, 45, 14, "一次更新覆盖整块", size=8.0, color=dg.GREY)

    # 右：全局共享
    for i, y in enumerate(ys):
        dg.box(ax, 74, y, 16, 12, "层 " + str(i + 1), fc=dg.ORANGE_BG,
               ec=dg.ORANGE, tc=dg.ORANGE, size=8.0)
        dg.arrow(ax, (82.2, y), (87.6, y), color=dg.ORANGE, lw=0.9)
    ax.add_patch(FancyBboxPatch((87.8, 30), 9, 56,
                                boxstyle="round,pad=0,rounding_size=0.8",
                                facecolor="white", edgecolor=dg.ORANGE, lw=0.9,
                                ls=(0, (3, 2.5))))
    dg.text(ax, 92.3, 58, NL.join(["共享", "记忆"]), size=8.0, color=dg.ORANGE)
    dg.text(ax, 74, 24, "全局共享", size=8.6, color=dg.ORANGE, bold=True)
    dg.text(ax, 74, 14, "记忆在层之间流动", size=8.0, color=dg.GREY)

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
