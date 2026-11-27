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


def fig02() -> None:
    """两遍上下文并行的时序：并行求增量、前缀和、并行出输出。"""
    fig, ax = dg.canvas(13.0, 7.6)

    rows = [70.0, 56.0, 42.0, 28.0]
    for i, y in enumerate(rows):
        dg.text(ax, 12.0, y, "设备 %d" % i, size=8.4, color=dg.GREY, ha="right")

    # 第一遍：四段并行
    for y in rows:
        dg.box(ax, 27.5, y, 23.0, 9.0, "算激活与增量", fc=dg.BLUE_BG,
               ec=dg.BLUE, tc=dg.BLUE, size=8.2, radius=0.8)

    # 前缀和：逐段传递，斜向推进
    starts = [43.0, 47.0, 51.0, 55.0]
    for y, sx in zip(rows, starts):
        dg.box(ax, sx + 3.0, y, 6.0, 9.0, "求和", fc=dg.ORANGE_BG,
               ec=dg.ORANGE, tc=dg.ORANGE, size=8.0, radius=0.8)
        dg.arrow(ax, (39.2, y), (sx - 0.2, y), color=dg.GREY, lw=0.9)
    for i in range(3):
        dg.arrow(ax, (starts[i] + 6.2, rows[i] - 4.2),
                 (starts[i + 1] - 0.2, rows[i + 1] + 4.2), color=dg.ORANGE,
                 lw=0.9, rad=0.15)

    # 第二遍：四段并行，用前缀权重出结果
    for y in rows:
        dg.box(ax, 78.0, y, 28.0, 9.0, "用前缀权重重算输出", fc=dg.GREEN_BG,
               ec=dg.GREEN, tc=dg.GREEN, size=8.2, radius=0.8)
        dg.arrow(ax, (61.4, y), (63.8, y), color=dg.GREY, lw=0.9)

    # 阶段分隔与标题
    for x in (41.0, 62.0):
        dg.line(ax, (x, 20.0), (x, 80.0), color="#E2E8F0", lw=0.8,
                ls=(0, (4, 3)))
    dg.text(ax, 27.5, 88.0, "第一遍　并行求增量", size=8.8, color=dg.BLUE,
            bold=True)
    dg.text(ax, 52.0, 88.0, "前缀和", size=8.8, color=dg.ORANGE, bold=True)
    dg.text(ax, 78.0, 88.0, "第二遍　并行出输出", size=8.8, color=dg.GREEN,
            bold=True)

    dg.line(ax, (6, 16.0), (94, 16.0), color="#E2E8F0", lw=0.8, ls=(0, (4, 3)))
    dg.text(ax, 50, 9.0, "段间只传一个部分和；用并行扫描时串行链只有对数深度",
            size=8.2, color=dg.GREY)

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
