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


def fig02() -> None:
    """三种记忆组织在更新粒度与可达范围上的位置，圆的大小表示容量。"""
    fig, ax = dg.canvas(13.0, 8.6)

    # 坐标轴
    dg.arrow(ax, (14, 20), (96, 20), color=dg.LINE, lw=0.9)
    dg.arrow(ax, (14, 20), (14, 96), color=dg.LINE, lw=0.9)
    dg.text(ax, 56, 7, "更新时间粒度：细 → 粗", size=8.6, color=dg.GREY)
    dg.text(ax, 3.5, 58, "记忆可达范围：单层 → 全栈", size=8.6, color=dg.GREY,
            rotate=90)
    dg.text(ax, 12.4, 36, "单层", size=7.8, color=dg.GREY, ha="right")
    dg.text(ax, 12.4, 80, "全栈", size=7.8, color=dg.GREY, ha="right")
    dg.text(ax, 26, 14.5, "每 16 token", size=7.8, color=dg.GREY)
    dg.text(ax, 80, 14.5, "每 2K 至 1M token", size=7.8, color=dg.GREY)

    # 四个位置，圆面积表示容量
    pts = [
        (27, 36, 110, dg.BLUE),
        (46, 36, 300, dg.GREEN),
        (78, 36, 980, dg.ORANGE),
        (78, 80, 560, dg.PURPLE),
    ]
    for x, y, s, c in pts:
        ax.scatter([x], [y], s=s, facecolor=c, edgecolor="white", lw=0.8,
                   alpha=0.45, zorder=4)

    # 图例
    dg.box(ax, 42, 62, 52, 27, fc="white", ec=dg.LINE, radius=1.0, lw=0.8)
    rows = [
        (dg.BLUE, "小批次 TTT 层", "利用率低于 5%"),
        (dg.GREEN, "深层内层", "粒度不变，容量变大"),
        (dg.ORANGE, "大块更新", "利用率至 70%，状态约四成"),
        (dg.PURPLE, "共享记忆", "两层递归，写入次数降一量级"),
    ]
    for i, (c, name, note) in enumerate(rows):
        y = 70.5 - i * 5.6
        ax.scatter([19.5], [y], s=64, facecolor=c, edgecolor="white", lw=0.7,
                   alpha=0.55, zorder=5)
        dg.text(ax, 22.5, y, name, size=8.0, color=dg.INK, ha="left")
        dg.text(ax, 39, y, note, size=7.6, color=dg.GREY, ha="left")

    dg.text(ax, 40, 43, "圆的大小表示单层能读到的状态容量", size=8.0,
            color=dg.GREY)

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
