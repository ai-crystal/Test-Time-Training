# -*- coding: utf-8 -*-
"""精通篇第 12 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch12"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 7.6)

    dg.box(ax, 22, 74, 30, 14, "什么时候更新", fc=dg.GREEN_BG, ec=dg.GREEN,
           tc=dg.GREEN, size=9.0, bold=True)
    dg.box(ax, 22, 48, 30, 14, "更新多少", fc=dg.GREEN_BG, ec=dg.GREEN,
           tc=dg.GREEN, size=9.0, bold=True)
    dg.box(ax, 74, 74, 30, 14, "安全与可控", fc=dg.PURPLE_BG, ec=dg.PURPLE,
           tc=dg.PURPLE, size=9.0, bold=True)
    dg.box(ax, 74, 48, 30, 14, "统一评测", fc=dg.PURPLE_BG, ec=dg.PURPLE,
           tc=dg.PURPLE, size=9.0, bold=True)

    dg.text(ax, 22, 88, "做得更稳", size=8.2, color=dg.GREEN)
    dg.text(ax, 74, 88, "做得更有用", size=8.2, color=dg.PURPLE)

    dg.box(ax, 48, 22, 56, 12, "共同约束：测试时标签不可得", fc=dg.BG,
           ec="#C9D2DD", size=8.6)
    dg.arrow(ax, (22, 40.6), (34, 28.6), color=dg.GREY, lw=0.9)
    dg.arrow(ax, (74, 40.6), (62, 28.6), color=dg.GREY, lw=0.9)

    dg.text(ax, 48, 6, "四个方向都受同一个约束，因此共享一部分工具：替代目标、稳定性分析、协议设计",
            size=8.2, color=dg.GREY)

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
