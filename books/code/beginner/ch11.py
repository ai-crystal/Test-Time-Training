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


def fig02() -> None:
    fig, ax = dg.canvas(13.0, 9.6)

    cols = (
        (38, dg.GREEN, "视觉自适应"),
        (62, dg.PURPLE, "序列结构"),
        (86, dg.BLUE, "大模型"),
    )

    dg.box(ax, 62, 95.5, 66, 6.0, "部署后遇到没见过的输入，或者上下文变长",
           fc=dg.BLUE_BG, ec=dg.BLUE, tc=dg.BLUE, size=9.0, bold=True)

    dg.line(ax, (38, 91.4), (86, 91.4), color=dg.LINE, lw=0.9)
    dg.line(ax, (62, 92.5), (62, 91.4), color=dg.LINE, lw=0.9)
    dg.line(ax, (38, 91.4), (38, 90.4), color=dg.LINE, lw=0.9)
    dg.line(ax, (86, 91.4), (86, 90.4), color=dg.LINE, lw=0.9)

    for x, color, name in cols:
        dg.text(ax, x, 88.6, name, size=8.8, color=color, bold=True)

    rows = (
        (79.5, "问题", ("输入分布变了", "上下文太长", "要吸收新信息")),
        (63.0, "改动", ("统计量与\n仿射参数", "层内快速权重", "部分权重与检索")),
        (46.5, "目标", ("熵与伪标签", "重建或\n下一 token", "下一 token 预测")),
        (30.0, "代价", ("崩溃与\n顺序敏感", "串行依赖\n与显存", "反传开销\n与延迟")),
    )
    for y, label, texts in rows:
        dg.text(ax, 22, y, label, size=8.8, color=dg.GREY, ha="right", bold=True)
        for (x, color, _), t in zip(cols, texts):
            dg.box(ax, x, y, 22, 11.5, t, fc="white", ec=color, tc=dg.INK, size=8.4)

    dg.text(ax, 22, 12, "代表方法", size=8.8, color=dg.GREY, ha="right", bold=True)
    methods = (
        "AdaBN 2016\nTENT 2020\nEATA 2022",
        "TTT 层 2024\nTitans 2024\nLaCT 2025",
        "TTT-NN 2023\nTTT-E2E 2025\n原地更新 2026",
    )
    for (x, color, _), t in zip(cols, methods):
        dg.box(ax, x, 12, 22, 17, t, fc="white", ec=color, tc=color, size=8.4,
               ls="--")

    for x, color, _ in cols:
        for y0, y1 in ((73.6, 69.0), (57.2, 52.4), (40.7, 35.9), (24.1, 20.8)):
            dg.arrow(ax, (x, y0), (x, y1), color=color, lw=0.9, rad=0.0)

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
