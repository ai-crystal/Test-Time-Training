# -*- coding: utf-8 -*-
"""第 6 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "beginner" / "images" / "ch06"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 7.6)

    tiers = (
        (18, dg.GREEN, dg.GREEN_BG, "只改统计量",
         NL.join(["重估归一化统计", "训练与测试统计量混合"]), "2020 前"),
        (50, dg.BLUE, dg.BLUE_BG, "改归一化仿射参数",
         NL.join(["TENT　熵最小化", "EATA　加正则与筛选", "SAR　锐度感知", "DeYO　多指标筛选"]), "2020—2024"),
        (82, dg.PURPLE, dg.PURPLE_BG, NL.join(["改特征提取器", "或全部参数"]),
         NL.join(["SHOT　信息最大化", "CoTTA　教师学生", "低秩适配　挂载模块"]), "2021 至今"),
    )
    for x, color, bg, head, body, year in tiers:
        dg.box(ax, x, 74, 28, 15, head, fc=bg, ec=color, tc=color, size=7.6 if NL in head else 9.0,
               bold=True, wrap=0)
        dg.text(ax, x, 60, year, size=8.0, color=dg.GREY, style="italic")
        dg.box(ax, x, 32, 28, 40, "", fc="white", ec="#DCE3EB", radius=1.4)
        dg.text(ax, x, 32, body, size=8.6, color=dg.INK)

    for x0 in (32, 64):
        dg.arrow(ax, (x0, 74), (x0 + 4, 74), color=dg.LINE, lw=1.0)

    dg.text(ax, 50, 6, "越往右，可改动的东西越多，能修的错误类型越多，稳定性风险也越大",
            size=8.4, color=dg.GREY, style="italic")

    dg.save(fig, OUT / "fig01.png")




def fig02() -> None:
    fig, ax = dg.canvas(13.0, 8.8)

    dg.line(ax, (16, 14), (88, 14), color=dg.LINE, lw=1.0)
    dg.line(ax, (16, 14), (16, 88), color=dg.LINE, lw=1.0)
    dg.arrow(ax, (88, 14), (95, 14), color=dg.LINE, lw=1.0, shrink=0)
    dg.arrow(ax, (16, 88), (16, 95), color=dg.LINE, lw=1.0, shrink=0)

    dg.text(ax, 53, 6, "可改动的东西：从少到多", size=8.4, color=dg.GREY)
    dg.text(ax, 8, 52, "约束强度：从弱到强", size=8.4, color=dg.GREY, rotate=90)

    dg.text(ax, 33, 88, "改得少，管得严", size=8.2, color="#8B96A5", style="italic")
    dg.text(ax, 78, 20, "改得多，管得松", size=8.2, color="#8B96A5", style="italic")

    pts = (
        (26, 18, "重估统计量", dg.GREEN),
        (41, 23, "TENT", dg.BLUE),
        (34, 46, "DeYO", dg.BLUE),
        (47, 62, "EATA", dg.BLUE),
        (53, 80, "SAR", dg.BLUE),
        (64, 33, "SHOT", dg.PURPLE),
        (84, 65, "CoTTA", dg.PURPLE),
    )
    for x, y, name, color in pts:
        ax.plot([x], [y], "o", markersize=7.5, color=color, zorder=6,
                markeredgecolor="white", markeredgewidth=1.0)
        dg.text(ax, x, y + 6.4, name, size=8.4, color=color, bold=True)

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
