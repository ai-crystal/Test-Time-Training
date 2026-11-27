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


def fig02() -> None:
    fig, ax = dg.canvas(13.0, 9.2)

    cols = (
        ("什么时候更新", 15, dg.GREEN, dg.GREEN_BG,
         "偏移信号与" + NL + "难样本难分",
         "反馈延迟与" + NL + "决策频率错位",
         "双样本检验" + NL + "非平稳决策"),
        ("更新多少", 37, dg.GREEN, dg.GREEN_BG,
         "预算与" + NL + "有效样本量",
         "稳定但" + NL + "不涨点",
         "PAC-Bayes 界" + NL + "谱半径估计"),
        ("安全与可控", 59, dg.PURPLE, dg.PURPLE_BG,
         "子空间归因" + NL + "不稳定",
         "在线安全约束" + NL + "测不全",
         "梯度投影" + NL + "影子模型"),
        ("统一评测", 81, dg.PURPLE, dg.PURPLE_BG,
         "偏移强度" + NL + "跨域不可标定",
         "预算单位" + NL + "不统一",
         "损失增量标定" + NL + "oracle 上界"),
    )

    for name, x, color, bg, s1, s2, tool in cols:
        dg.box(ax, x, 89, 20, 9, name, fc=bg, ec=color, tc=color, size=8.6,
               bold=True)
        dg.box(ax, x, 68, 20, 14, s1, fc="white", ec=color, tc=dg.INK,
               size=7.4)
        dg.box(ax, x, 47, 20, 14, s2, fc="white", ec=color, tc=dg.INK,
               size=7.4)
        dg.box(ax, x, 24, 20, 14, tool, fc=dg.ORANGE_BG, ec=dg.ORANGE,
               tc=dg.ORANGE, size=7.4)
        dg.arrow(ax, (x, 60.6), (x, 54.4), color=color, lw=0.8, mut=6)
        dg.arrow(ax, (x, 39.6), (x, 31.4), color=color, lw=0.8, mut=6)

    dg.text(ax, 50, 79.8, "上方是方向，中间两格是子问题，下方橙色格是各自最缺的工具",
            size=7.6, color=dg.GREY)
    dg.text(ax, 50, 7, "通用工具可以共享，各自最缺的那一件几乎不重叠",
            size=8.0, color=dg.GREY)

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
