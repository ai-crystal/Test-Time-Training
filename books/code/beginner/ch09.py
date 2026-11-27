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


def fig02() -> None:
    """三条路线的选型路径。"""
    fig, ax = dg.canvas(13.0, 10.2)

    cols = (
        (19, dg.BLUE, dg.BLUE_BG, "能训练，目标为长上下文",
         "改结构", "调快速权重", "要大规模训练，显存吃紧", "毫秒级"),
        (50, dg.PURPLE, dg.PURPLE_BG, "不能训练，但能再训一次",
         "改参数", "调读出层", "要反传，目标要对齐", "秒级"),
        (81, dg.GREEN, dg.GREEN_BG, "都不能，材料可检索",
         "改检索", "调临时微调", "延迟高，索引要维护", "分钟级"),
    )

    dg.box(ax, 50, 93, 40, 8.5, "部署后要吸收新信息", fc=dg.BG, ec=dg.LINE, size=9.0)
    dg.line(ax, (19, 84.6), (81, 84.6), color=dg.LINE, lw=0.9)
    dg.arrow(ax, (50, 88.7), (50, 84.8), color=dg.LINE, lw=0.9)

    for x, color, bg, cond, route, what, cost, lat in cols:
        dg.arrow(ax, (x, 84.6), (x, 82.2), color=dg.LINE, lw=0.9)
        dg.box(ax, x, 76, 30, 11.5, cond, fc="white", ec=dg.LINE, size=8.4)
        dg.arrow(ax, (x, 70.2), (x, 62.2), color=color, lw=1.0)
        dg.box(ax, x, 56, 26, 12, NL.join([route, what]), fc=bg, ec=color,
               tc=color, size=8.8, bold=True)
        dg.arrow(ax, (x, 49.9), (x, 42.2), color=color, lw=1.0)
        dg.box(ax, x, 36, 30, 11.5, cost, fc="white", ec=color, tc=dg.INK,
               size=8.4, ls=(0, (4, 2.5)))
        dg.arrow(ax, (x, 30.2), (x, 24.2), color=dg.LINE, lw=0.9)
        dg.box(ax, x, 20, 18, 7.5, lat, fc=dg.BG, ec=dg.LINE, size=8.4)

    dg.line(ax, (4, 12.5), (96, 12.5), color="#DDE3EA", lw=0.9, ls=(0, (3, 3)))
    dg.box(ax, 50, 6.5, 92, 8, "共同前提：评测协议一致 · 定期复位 · 状态隔离 · 可关闭回滚",
           fc=dg.BG, ec=dg.LINE, size=8.6, tc=dg.GREY)

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
