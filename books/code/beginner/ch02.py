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


def fig03() -> None:
    fig, ax = dg.canvas(13.0, 8.0)

    def panel(x0, y0, w, h, xticks, yticks, xlab, ylab, xmax=1.0, ymax=1.0,
              yfmt="%.1f"):
        dg.line(ax, (x0, y0), (x0 + w, y0), color=dg.LINE, lw=1.0)
        dg.line(ax, (x0, y0), (x0, y0 + h), color=dg.LINE, lw=1.0)
        for t in xticks:
            xx = x0 + w * t / xmax
            dg.line(ax, (xx, y0), (xx, y0 - 1.3), color=dg.LINE, lw=0.9)
            dg.text(ax, xx, y0 - 4.4, "%g" % t, size=8.0, color=dg.GREY)
        for v in yticks:
            yy = y0 + h * v / ymax
            dg.line(ax, (x0, yy), (x0 - 1.3, yy), color=dg.LINE, lw=0.9)
            dg.text(ax, x0 - 2.9, yy, yfmt % v, size=8.0, color=dg.GREY, ha="right")
        dg.text(ax, x0 + w / 2, 7.5, xlab, size=8.4, color=dg.GREY)
        dg.text(ax, x0 - 9.6, y0 + h / 2, ylab, size=8.4, color=dg.GREY, rotate=90)
        return (lambda x: x0 + w * x / xmax), (lambda v: y0 + h * v / ymax)

    # 左：不同曲率方向上的残余偏差随步数衰减
    x0, y0, w, h = 14.0, 20.0, 33.0, 52.0
    fx, fy = panel(x0, y0, w, h, (0, 5, 10, 15, 20), (0.0, 0.5, 1.0),
                   "更新步数", "残余比例", xmax=20.0, ymax=1.0)
    ks = np.arange(0, 21)
    items = ((1.0, dg.RED, "大曲率"), (0.3, dg.BLUE, "中等曲率"),
             (0.05, dg.GREEN, "小曲率"))
    for lam, color, _ in items:
        ys = np.clip((1.0 - lam) ** ks, 0, 1)
        ax.plot(fx(ks), fy(ys), color=color, lw=1.5, zorder=3,
                marker="o", ms=2.0, mfc=color, mec=color)
    for i, (_, color, name) in enumerate(items):
        yy = 68.0 - i * 4.4
        dg.line(ax, (x0 + 16.0, yy), (x0 + 20.0, yy), color=color, lw=1.6)
        dg.text(ax, x0 + 21.0, yy, name, size=8.2, color=dg.INK, ha="left")

    # 右：一步之后的残余随步长的变化，两个曲率方向各占一半
    gx0, gy0, gw, gh = 60.0, 20.0, 32.0, 52.0
    gx, gy = panel(gx0, gy0, gw, gh, (0, 1, 2), (0.0, 0.5, 1.0),
                   "步长与最优步长之比", "一步后残余", xmax=2.2, ymax=1.15)
    eta = np.linspace(0.0, 2.05, 240)
    res = np.sqrt(0.5 * (1 - eta) ** 2 + 0.5 * (1 - 0.05 * eta) ** 2)
    ax.plot(gx(eta), gy(res), color=dg.BLUE, lw=1.6, zorder=3)
    dg.line(ax, (gx(1.0), gy0), (gx(1.0), gy(0.66)), color=dg.GREY, lw=0.9,
            ls=(0, (3, 2.5)))
    dg.text(ax, gx(1.0) + 0.8, gy(0.26), "最优步长", size=8.2, color=dg.GREY, ha="left")
    dg.line(ax, (gx(2.0), gy0), (gx(2.0), gy(1.02)), color=dg.RED, lw=0.9,
            ls=(0, (3, 2.5)))
    dg.text(ax, gx(1.48), gy(1.10), "两倍处发散", size=8.2, color=dg.RED)

    dg.text(ax, 30.5, 84.0, "曲率决定衰减速度", size=9.2, color=dg.INK, bold=True)
    dg.text(ax, 76.0, 84.0, "步长过大则振荡发散", size=9.2, color=dg.INK, bold=True)
    ax.set_ylim(3.0, 90.0)
    dg.save(fig, OUT / "fig03.png")


def fig04() -> None:
    fig, ax = dg.canvas(13.0, 7.2)

    cx_a, cx_b, cy_a, cy_b = 22.0, 60.0, 46.0, 78.0
    bw, bh = 30.0, 15.0

    dg.box(ax, cx_a, cy_b, bw, bh,
           NL.join(["偏移输入", "多数类样本占优"]), fc=dg.BLUE_BG, ec=dg.BLUE,
           tc=dg.BLUE, size=8.8)
    dg.box(ax, cx_b, cy_b, bw, bh,
           NL.join(["预测偏向", "训练时的多数类"]), fc=dg.RED_BG, ec=dg.RED,
           tc=dg.RED, size=8.8)
    dg.box(ax, cx_b, cy_a, bw, bh,
           NL.join(["熵下降", "低熵样本权重更大"]), fc=dg.ORANGE_BG,
           ec=dg.ORANGE, tc=dg.ORANGE, size=8.8)
    dg.box(ax, cx_a, cy_a, bw, bh,
           NL.join(["少数类被拉走", "预测频率更偏"]), fc=dg.PURPLE_BG,
           ec=dg.PURPLE, tc=dg.PURPLE, size=8.8)

    dg.arrow(ax, (cx_a + bw / 2 + 0.8, cy_b), (cx_b - bw / 2 - 0.8, cy_b),
             color=dg.GREY, lw=1.1, mut=8)
    dg.arrow(ax, (cx_b, cy_b - bh / 2 - 0.8), (cx_b, cy_a + bh / 2 + 0.8),
             color=dg.GREY, lw=1.1, mut=8)
    dg.arrow(ax, (cx_b - bw / 2 - 0.8, cy_a), (cx_a + bw / 2 + 0.8, cy_a),
             color=dg.GREY, lw=1.1, mut=8)
    dg.arrow(ax, (cx_a, cy_a + bh / 2 + 0.8), (cx_a, cy_b - bh / 2 - 0.8),
             color=dg.GREY, lw=1.1, mut=8)

    dg.text(ax, 41.0, 34.0, "每转一圈，类别频率更偏一截", size=8.6,
            color=dg.GREY)

    dg.box(ax, 50.0, 20.0, 84.0, 11.0,
           "打断点　筛选低熵样本　约束批内类别　定期回滚", fc=dg.GREEN_BG,
           ec=dg.GREEN, tc=dg.GREEN, size=8.4)

    ax.set_ylim(12.0, 89.0)
    dg.save(fig, OUT / "fig04.png")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
