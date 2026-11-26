# -*- coding: utf-8 -*-
"""第 9 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "beginner" / "images" / "ch09"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 8.0)

    lanes = (
        (82, dg.BLUE, "改结构",
         [("上下文", "white", dg.LINE), ("TTT 层", dg.BLUE_BG, dg.BLUE),
          ("快速权重", dg.BLUE_BG, dg.BLUE), ("输出", "white", dg.LINE)]),
        (52, dg.PURPLE, "改参数",
         [("上下文", "white", dg.LINE), (NL.join(["下一 token", "预测损失"]), dg.PURPLE_BG, dg.PURPLE),
          ("更新部分权重", dg.PURPLE_BG, dg.PURPLE), ("输出", "white", dg.LINE)]),
        (22, dg.GREEN, "改检索",
         [("输入", "white", dg.LINE), ("近邻语料", dg.GREEN_BG, dg.GREEN),
          ("临时微调", dg.GREEN_BG, dg.GREEN), ("输出", "white", dg.LINE)]),
    )
    for y, color, tag, boxes in lanes:
        dg.text(ax, 3, y, tag, size=8.8, color=color, bold=True, ha="left")
        x = 25
        for i, (label, bg, ec) in enumerate(boxes):
            size = 7.8 if "预测损失" in label else 8.4
            dg.box(ax, x, y, 17.5, 12.5, label, fc=bg, ec=ec,
                   tc=color if bg != "white" else dg.INK, size=size)
            if i < len(boxes) - 1:
                dg.arrow(ax, (x + 8.9, y), (x + 12.1, y), color=dg.LINE, lw=0.9)
            x += 21

    dg.text(ax, 50, 6, "信息最终落在哪里：快速权重、模型参数，或者只落在上下文里", size=8.4,
            color=dg.GREY, style="italic")

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
