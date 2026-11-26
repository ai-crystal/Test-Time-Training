# -*- coding: utf-8 -*-
"""精通篇第 5 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch05"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 7.6)

    cols = (
        (18, dg.ORANGE, "样本加权",
         NL.join(["损失小、一致性强", "的样本权重高"]), "w 权重"),
        (50, dg.GREEN, "参数正则",
         NL.join(["把参数拉在初始值", "附近，限制幅度"]), "λ (θ0 − θ)"),
        (82, dg.PURPLE, "样本筛选",
         NL.join(["直接决定哪些样本", "参与更新"]), "保留子集"),
    )
    for x, color, head, body, term in cols:
        dg.box(ax, x, 72, 26, 14, head, fc="white", ec=color, tc=color,
               size=9.2, bold=True)
        dg.text(ax, x, 55, body, size=8.4, color=dg.INK)
        dg.text(ax, x, 43, term, size=8.6, color=color, style="italic")
        dg.arrow(ax, (x, 38), (x, 30), color=color, lw=1.0)

    dg.box(ax, 50, 20, 74, 14, "θ ← θ − η Σ w 梯度 + ηλ(θ0 − θ)",
           fc=dg.BG, ec="#C9D2DD", size=9.4)

    dg.text(ax, 50, 6, "三处选择决定了方法的性格：权重函数、拉力系数、保留规则", size=8.4,
            color=dg.GREY)

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
