# -*- coding: utf-8 -*-
"""第 8 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "beginner" / "images" / "ch08"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 8.0)

    rows = (
        (80, dg.GREEN, "部署后自适应", ("冻结的主干", "white", dg.LINE),
         ("小适配模块", dg.GREEN_BG, dg.GREEN), "测试时只更新右边的模块"),
        (52, dg.BLUE, "TTT 层", ("主干各层", dg.BLUE_BG, dg.BLUE),
         ("层内快速权重", dg.BLUE_BG, dg.BLUE), "权重在前向过程中被写入"),
        (24, dg.PURPLE, "端到端 TTT", ("整个模型", dg.PURPLE_BG, dg.PURPLE),
         ("上下文压进权重", dg.PURPLE_BG, dg.PURPLE), "训练与推理用同一个目标"),
    )
    for y, color, tag, p1, p2, note in rows:
        dg.text(ax, 2, y, tag, size=8.6, color=color, bold=True, ha="left")
        dg.box(ax, 38, y, 22, 13, p1[0], fc=p1[1], ec=p1[2],
               tc=color if p1[1] != "white" else dg.INK, size=8.6)
        dg.box(ax, 65, y, 22, 13, p2[0], fc=p2[1], ec=p2[2], tc=color, size=8.6)
        dg.text(ax, 38, y - 11, note, size=8.2, color=dg.GREY, ha="left")

    dg.line(ax, (2, 66), (98, 66), color="#E2E8F0", lw=0.8, ls=(0, (4, 3)))
    dg.line(ax, (2, 38), (98, 38), color="#E2E8F0", lw=0.8, ls=(0, (4, 3)))

    dg.text(ax, 50, 5, "三者都用梯度，区别在于梯度落在哪一层、什么时候落", size=8.4,
            color=dg.GREY, style="italic")

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
