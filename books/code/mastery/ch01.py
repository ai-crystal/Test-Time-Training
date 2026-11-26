# -*- coding: utf-8 -*-
"""精通篇第 1 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch01"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 7.4)

    dg.box(ax, 13, 74, 20, 16, NL.join(["源分布", "P_S"]), fc=dg.BLUE_BG,
           ec=dg.BLUE, tc=dg.BLUE, size=9.2)
    dg.box(ax, 39, 74, 20, 16, NL.join(["训练所得参数", "θ_S"]), fc="white",
           ec=dg.LINE, size=9.0)

    dg.box(ax, 39, 34, 22, 16, NL.join(["替代目标", "ℓ_ssl(x; θ)"]),
           fc=dg.ORANGE_BG, ec=dg.ORANGE, tc=dg.ORANGE, size=8.8)
    dg.box(ax, 70, 34, 20, 16, NL.join(["更新后参数", "θ′(x)"]), fc="white",
           ec=dg.LINE, size=8.8)
    dg.box(ax, 70, 74, 22, 16, NL.join(["目标分布上的", "真实风险"]),
           fc=dg.RED_BG, ec=dg.RED, tc=dg.RED, size=8.8)

    dg.arrow(ax, (23.4, 74), (28.6, 74), color=dg.GREY, lw=1.0)
    dg.arrow(ax, (39, 65.6), (39, 42.4), color=dg.ORANGE, lw=1.0,
             label="只用 x", lsize=8.0, loff=(6.2, 0))
    dg.arrow(ax, (50.4, 34), (59.6, 34), color=dg.GREY, lw=1.0,
             label="一步梯度", lsize=8.0, loff=(0, 3.2))
    dg.arrow(ax, (70, 42.4), (70, 65.6), color=dg.RED, lw=1.0)
    dg.arrow(ax, (58.8, 74), (49.4, 74), color=dg.RED, lw=0.9,
             ls=(0, (4, 2.5)))
    dg.text(ax, 70, 90, "这一项算不出来，只能间接逼近", size=8.2, color=dg.RED)

    dg.line(ax, (6, 52), (46, 52), color="#E2E8F0", lw=0.8, ls=(0, (4, 3)))
    dg.text(ax, 26, 47, "训练阶段", size=8.0, color=dg.GREY, style="italic")
    dg.text(ax, 56, 6, "测试阶段：没有标签，替代目标承担全部监督", size=8.4,
            color=dg.GREY)

    dg.save(fig, OUT / "fig01.png")


if __name__ == "__main__":
    fig01()
