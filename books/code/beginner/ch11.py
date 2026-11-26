# -*- coding: utf-8 -*-
"""第 11 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "beginner" / "images" / "ch11"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 9.0)

    dg.box(ax, 15, 50, 26, 20, NL.join(["部署后遇到", "没见过的输入"]),
           fc=dg.BLUE_BG, ec=dg.BLUE, tc=dg.BLUE, size=9.2, bold=True)

    mids = (
        (85, dg.GREY, "训练阶段动手",
         NL.join(["数据增强", "域泛化", "对抗鲁棒训练"]), "从现在起就不怕变"),
        (55, dg.GREEN, "部署后不改参数",
         NL.join(["测试时增强投票", "测试时计算", "只重估统计量"]), "不动权重，只动过程或统计"),
        (22, dg.PURPLE, "部署后改参数",
         NL.join(["熵最小化与伪标签", "TTT 层与记忆模块", "整模型在线更新"]), "梯度落到参数上"),
    )
    for y, color, head, body, note in mids:
        dg.box(ax, 48, y, 26, 15, head, fc="white", ec=color, tc=color,
               size=8.8, bold=True)
        dg.arrow(ax, (28.2, 50 + (y - 50) * 0.25), (34.8, y), color=dg.LINE,
                 lw=1.0, rad=0.0)
        dg.text(ax, 64, y, body, size=8.6, color=dg.INK, ha="left")
        dg.text(ax, 64, y - 13, note, size=8.0, color=dg.GREY, ha="left",
                style="italic")

    dg.text(ax, 50, 2, "三个维度可以叠在一起看，同一片叶子上常挂着多个方法", size=8.4,
            color=dg.GREY, style="italic")

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
