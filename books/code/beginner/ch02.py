# -*- coding: utf-8 -*-
"""第 2 章插图。"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

import diagram as dg

OUT = dg.root() / "books" / "beginner" / "images" / "ch02"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 7.6)

    dg.box(ax, 12, 78, 17, 15, NL.join(["测试图像", "x"]), fc=dg.BLUE_BG,
           ec=dg.BLUE, tc=dg.BLUE, size=9.2)
    dg.box(ax, 36.5, 78, 20, 15, NL.join(["四种旋转", "0°/90°/180°/270°"]),
           fc="white", ec=dg.LINE, size=8.8)
    dg.box(ax, 61, 78, 17, 15, NL.join(["模型", "f(θ)"]), fc=dg.BLUE_BG,
           ec=dg.BLUE, tc=dg.BLUE, size=9.2)
    dg.box(ax, 85, 78, 20, 15, NL.join(["旋转类别", "预测"]), fc="white",
           ec=dg.LINE, size=8.8)

    for x0, x1 in ((20.5, 26.5), (46.5, 52.5), (69.5, 75)):
        dg.arrow(ax, (x0, 78), (x1, 78), color=dg.GREY, lw=1.0)

    dg.box(ax, 85, 33, 20, 13, "交叉熵损失", fc=dg.ORANGE_BG, ec=dg.ORANGE,
           tc=dg.ORANGE, size=9.2)
    dg.arrow(ax, (85, 70.5), (85, 38.5), color=dg.ORANGE, lw=1.0,
             label="标签已知", lsize=8.2, loff=(6.5, 0))

    dg.box(ax, 55, 33, 22, 13, NL.join(["一步更新", "θ′ = θ − η g"]),
           fc=dg.PURPLE_BG, ec=dg.PURPLE, tc=dg.PURPLE, size=9.2)
    dg.arrow(ax, (74.8, 33), (66.2, 33), color=dg.PURPLE, lw=1.0)

    dg.box(ax, 24, 33, 22, 13, NL.join(["用 θ′ 预测", "原始图像"]), fc="white",
           ec=dg.LINE, size=9.2)
    dg.arrow(ax, (43.8, 33), (35.2, 33), color=dg.PURPLE, lw=1.0)

    # 反传到模型
    dg.arrow(ax, (78, 38.5), (67.5, 70.5), color=dg.PURPLE, lw=1.0, rad=0.26,
             ls=(0, (4, 2.5)))
    dg.text(ax, 63.5, 53, "对 θ 求梯度", size=8.2, color=dg.PURPLE, bbox=True)

    dg.text(ax, 24, 12, "只更新归一化层的缩放与平移，用完即弃", size=8.4,
            color=dg.GREY)
    dg.text(ax, 85, 12, "自监督目标，无需人工标注", size=8.4, color=dg.GREY)

    dg.save(fig, OUT / "fig01.png")


def fig02() -> None:
    fig = plt.figure(figsize=(13.0 / 2.54, 7.4 / 2.54), dpi=300)

    # 左：参数空间
    ax1 = fig.add_axes([0.02, 0.08, 0.44, 0.84])
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.set_aspect("equal")
    ax1.axis("off")
    for i, (w, h) in enumerate(((8.4, 6.2), (6.2, 4.4), (4.0, 2.7))):
        ax1.add_patch(Ellipse((5.1, 5.0), w, h, angle=18, facecolor="none",
                              edgecolor="#CBD5E1", lw=0.9,
                              ls="-" if i == 0 else (0, (3, 3))))
    ax1.text(5.1, 9.2, "损失曲面的等高线", fontsize=8.2, color=dg.GREY,
             ha="center")
    ax1.scatter([3.3], [6.3], s=26, color=dg.INK, zorder=4)
    ax1.text(2.75, 6.85, "θ", fontsize=9, color=dg.INK)
    ax1.annotate("", xy=(6.2, 4.1), xytext=(3.5, 6.15),
                 arrowprops=dict(arrowstyle="-|>", color=dg.PURPLE, lw=1.2))
    ax1.scatter([6.2], [4.1], s=26, color=dg.PURPLE, zorder=4)
    ax1.text(6.55, 4.35, "θ′", fontsize=9, color=dg.PURPLE)
    ax1.text(4.4, 4.55, "−ηg", fontsize=8.6, color=dg.PURPLE)
    ax1.text(5.1, 0.5, "参数空间", fontsize=9.2, color=dg.INK, ha="center",
             fontweight="bold")

    # 右：特征空间
    ax2 = fig.add_axes([0.52, 0.08, 0.46, 0.84])
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.set_aspect("equal")
    ax2.axis("off")

    rng = np.random.default_rng(3)
    a = rng.normal([3.2, 5.4], [0.85, 0.85], size=(22, 2))
    b = rng.normal([6.6, 5.4], [0.85, 0.85], size=(22, 2))
    ax2.scatter(a[:, 0], a[:, 1], s=14, color=dg.BLUE, alpha=0.8, lw=0)
    ax2.scatter(b[:, 0], b[:, 1], s=14, color=dg.ORANGE, alpha=0.8, lw=0)

    ys = np.linspace(1.9, 9.5, 50)
    ax2.plot(np.full_like(ys, 4.9), ys, color=dg.INK, lw=1.3)
    ax2.plot(np.full_like(ys, 4.9) + 0.02 * (ys - 5) ** 2, ys, color=dg.RED,
             lw=1.3, ls=(0, (4, 2.5)))

    ax2.annotate("", xy=(5.5, 3.4), xytext=(4.95, 3.4),
                 arrowprops=dict(arrowstyle="-|>", color=dg.PURPLE, lw=1.0))
    ax2.text(1.2, 9.4, "特征空间", fontsize=9.2, color=dg.INK, ha="left",
             fontweight="bold")
    ax2.plot([1.4, 2.4], [0.9, 0.9], color=dg.INK, lw=1.3)
    ax2.text(2.6, 0.9, "更新前", fontsize=8.0, color=dg.INK, ha="left",
             va="center")
    ax2.plot([5.6, 6.6], [0.9, 0.9], color=dg.RED, lw=1.3, ls=(0, (4, 2.5)))
    ax2.text(6.8, 0.9, "更新后", fontsize=8.0, color=dg.RED, ha="left",
             va="center")

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
