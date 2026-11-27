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




def fig02() -> None:
    """一维展开分块与二维分块的对比。"""
    fig, ax = dg.canvas(13.0, 6.8)

    cols = (dg.BLUE_BG, dg.ORANGE_BG, dg.GREEN_BG)
    edges = (dg.BLUE, dg.ORANGE, dg.GREEN)

    dg.text(ax, 20, 93, "一维分块　按行展开后切段", size=9.2, color=dg.BLUE,
            bold=True)
    dg.text(ax, 70, 93, "二维分块　按方块切分", size=9.2, color=dg.GREEN,
            bold=True)

    # 左：3 行 4 列图块，每行一段
    for r in range(3):
        for c in range(4):
            dg.box(ax, 8.5 + c * 6.2, 84 - r * 6, 5.9, 5.9, str(r * 4 + c + 1),
                   fc=cols[r], ec=edges[r], tc=dg.INK, size=7.0, radius=0.8,
                   lw=0.8)

    # 左：按行展开成序列
    for i in range(12):
        dg.box(ax, 4.4 + i * 3.05, 55, 2.85, 6.6, str(i + 1),
               fc=cols[i // 4], ec=edges[i // 4], tc=dg.INK, size=7.4,
               radius=0.7, lw=0.7)
    dg.arrow(ax, (20, 68.4), (20, 59.8), color=dg.GREY, lw=0.9)
    dg.text(ax, 22.4, 64.5, "展开", size=8.2, color=dg.GREY, ha="left")
    dg.text(ax, 20, 44, "相邻行被切开，块内只剩横向邻接", size=8.4,
            color=dg.GREY)

    # 右：4x4 图块，2x2 一块
    cols2 = (dg.BLUE_BG, dg.ORANGE_BG, dg.GREEN_BG, dg.PURPLE_BG)
    edges2 = (dg.BLUE, dg.ORANGE, dg.GREEN, dg.PURPLE)
    for r in range(4):
        for c in range(4):
            k = (r // 2) * 2 + (c // 2)
            dg.box(ax, 58 + c * 6.2, 84 - r * 6, 5.9, 5.9, str(r * 4 + c + 1),
                   fc=cols2[k], ec=edges2[k], tc=dg.INK, size=7.0, radius=0.8,
                   lw=0.8)
    dg.text(ax, 70, 44, "一块覆盖相邻行列，二维邻接保住", size=8.4,
            color=dg.GREY)

    dg.line(ax, (46, 90), (46, 40), color="#E2E8F0", lw=0.8, ls=(0, (4, 3)))
    dg.text(ax, 50, 26, "行列数不能被块整除时，末行末列补齐并加掩码", size=8.4,
            color=dg.GREY, style="italic")

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
