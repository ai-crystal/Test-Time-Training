# -*- coding: utf-8 -*-
"""第 5 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "beginner" / "images" / "ch05"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 8.0)

    dg.line(ax, (49.5, 10), (49.5, 92), color="#DDE3EA", lw=0.9, ls=(0, (5, 4)))
    dg.text(ax, 24, 96, "训练阶段", size=9.4, color=dg.INK, bold=True)
    dg.text(ax, 75, 96, "测试阶段", size=9.4, color=dg.INK, bold=True)

    # 训练
    dg.box(ax, 12, 50, 15, 13, NL.join(["图像与", "标签"]), fc="white",
           ec=dg.LINE, size=8.6)
    dg.box(ax, 33, 50, 16, 28, "共享主干", fc=dg.BLUE_BG, ec=dg.BLUE,
           tc=dg.BLUE, size=9.2, bold=True)
    dg.arrow(ax, (19.8, 50), (24.8, 50), color=dg.GREY, lw=1.0)
    dg.box(ax, 44, 78, 12, 11, "分类头", fc="white", ec=dg.BLUE, size=8.6)
    dg.box(ax, 44, 22, 12, 11, "旋转头", fc="white", ec=dg.ORANGE, size=8.6)
    dg.arrow(ax, (37, 60), (40.5, 74), color=dg.BLUE, lw=1.0)
    dg.arrow(ax, (37, 40), (40.5, 26), color=dg.ORANGE, lw=1.0)
    dg.text(ax, 44, 89, "交叉熵", size=8.2, color=dg.BLUE)
    dg.text(ax, 44, 11, "旋转损失", size=8.2, color=dg.ORANGE)

    # 测试
    dg.box(ax, 56, 50, 13, 13, "测试图像", fc="white", ec=dg.LINE, size=8.6)
    dg.box(ax, 71, 53, 15, 30, "主干", fc=dg.BLUE_BG, ec=dg.BLUE, tc=dg.BLUE,
           size=9.2, bold=True)
    dg.arrow(ax, (62.7, 53), (63.2, 53), color=dg.GREY, lw=1.0)
    dg.box(ax, 90, 70, 14, 11, "旋转头", fc="white", ec=dg.ORANGE, size=8.4)
    dg.box(ax, 90, 36, 14, 11, "分类头", fc="white", ec=dg.BLUE, size=8.4)
    dg.arrow(ax, (78.6, 62), (82.7, 67), color=dg.ORANGE, lw=1.0)
    dg.arrow(ax, (78.6, 44), (82.7, 38.5), color=dg.BLUE, lw=1.0)
    dg.text(ax, 90, 24, "输出预测", size=8.2, color=dg.GREY)

    dg.text(ax, 71, 20, "按旋转损失走一步", size=8.2, color=dg.PURPLE)
    dg.arrow(ax, (71, 24), (71, 36.5), color=dg.PURPLE, lw=0.9,
             ls=(0, (3, 2.5)))

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
