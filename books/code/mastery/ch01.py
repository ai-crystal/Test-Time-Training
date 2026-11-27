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




def fig02() -> None:
    """三种偏移在联合分布两种分解中的位置。"""
    fig, ax = dg.canvas(13.0, 8.0)

    dg.text(ax, 50, 95, "蓝：不变　　红：改变　　灰：未必改变", size=8.0,
            color=dg.GREY)

    dg.box(ax, 50, 85, 32, 9, "联合分布 p(x,y)", fc=dg.BLUE_BG, ec=dg.BLUE,
           tc=dg.BLUE, size=9.0)
    dg.arrow(ax, (44, 80.4), (32, 78.0), color=dg.LINE, lw=0.9)
    dg.arrow(ax, (56, 80.4), (68, 78.0), color=dg.LINE, lw=0.9)

    dg.text(ax, 27, 75.6, "分解一　p(x,y) = p(y|x) · p(x)", size=8.6,
            color=dg.INK)
    dg.text(ax, 74, 75.6, "分解二　p(x,y) = p(x|y) · p(y)", size=8.6,
            color=dg.INK)

    dg.group(ax, 27, 59, 46, 16)
    dg.group(ax, 74, 59, 46, 16)

    dg.box(ax, 16, 59, 17, 12, "p(y|x)", fc=dg.BLUE_BG, ec=dg.BLUE,
           tc=dg.BLUE, size=9.2)
    dg.box(ax, 38, 59, 17, 12, "p(x)", fc=dg.RED_BG, ec=dg.RED,
           tc=dg.RED, size=9.2)
    dg.box(ax, 63, 59, 17, 12, "p(x|y)", fc="white", ec=dg.LINE,
           tc=dg.GREY, size=9.2, ls=(0, (3, 2)))
    dg.box(ax, 85, 59, 17, 12, "p(y)", fc=dg.RED_BG, ec=dg.RED,
           tc=dg.RED, size=9.2)

    dg.text(ax, 16, 45.8, "概念偏移在此", size=8.0, color=dg.RED)
    dg.text(ax, 38, 45.8, "协变量偏移在此", size=8.0, color=dg.RED)
    dg.text(ax, 63, 45.8, "标签偏移下不变", size=8.0, color=dg.BLUE)
    dg.text(ax, 85, 45.8, "标签偏移在此", size=8.0, color=dg.RED)

    dg.line(ax, (8, 38.5), (96, 38.5), color="#E2E8F0", lw=0.8, ls=(0, (4, 3)))

    rows = [
        (29, "协变量偏移", "只让输入分布变，条件分布保持", dg.RED),
        (19.5, "标签偏移", "只让标签先验变，类条件分布保持", dg.RED),
        (10, "概念偏移", "后验自身改变，两种写法都找不到不变量", dg.RED),
    ]
    for y, name, note, color in rows:
        dg.box(ax, 15, y, 22, 7.5, name, fc="white", ec=color, tc=color,
               size=8.8)
        dg.text(ax, 29, y, note, size=8.2, color=dg.INK, ha="left")

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
