# -*- coding: utf-8 -*-
"""精通篇第 3 章插图。"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch03"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 7.6)

    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    cx, cy, rx, ry = 38, 46, 22, 24
    ax.add_patch(Ellipse((cx, cy), 2 * rx, 2 * ry, facecolor="#F7F9FC",
                         edgecolor="#C3CDDA", lw=0.9, ls=(0, (4, 3)), zorder=1))
    ax.add_patch(Ellipse((cx, cy), rx, ry, facecolor="none",
                         edgecolor="#E3E9F0", lw=0.8, zorder=1))

    ax.scatter([cx], [cy], s=26, color=dg.INK, zorder=4)
    dg.text(ax, cx - 12, cy + 9, "源域特征中心", size=8.0, color=dg.GREY)

    v = np.array([24.0, -17.0])
    full = np.array([cx, cy]) + v
    # 与椭圆的交点
    t = 1.0 / np.sqrt((v[0] / rx) ** 2 + (v[1] / ry) ** 2)
    part = np.array([cx, cy]) + v * t

    ax.annotate("", xy=tuple(full), xytext=(cx, cy),
                arrowprops=dict(arrowstyle="-|>", color=dg.RED, lw=1.3))
    dg.text(ax, full[0] + 2, full[1] - 4, "无约束的更新", size=8.2, color=dg.RED,
            ha="left")

    ax.annotate("", xy=tuple(part), xytext=(cx, cy),
                arrowprops=dict(arrowstyle="-|>", color=dg.BLUE, lw=1.3))
    dg.text(ax, part[0] - 6, part[1] - 11, "截断到约束内", size=8.2,
            color=dg.BLUE, ha="center")

    ax.plot([full[0], part[0]], [full[1], part[1]], color=dg.GREY, lw=0.8,
            ls=(0, (2, 2)))

    dg.text(ax, 8, 12, "对齐项的等距线", size=8.0, color=dg.GREY, ha="left")
    dg.text(ax, 72, 84, NL.join(["约束越大，", "能走的路径越短"]), size=8.4,
            color=dg.INK, ha="left")
    dg.text(ax, 72, 62, NL.join(["约束为零时，", "更新可能走到很远"]), size=8.4,
            color=dg.GREY, ha="left")

    dg.save(fig, OUT / "fig01.png")


def fig02() -> None:
    fig, ax = dg.canvas(13.0, 9.2)

    cols = [
        dict(x=18, title="统计量参照", tc=dg.BLUE, ec=dg.BLUE,
             rows=(("存", "均值协方差"), ("算", "解三角方程"),
                   ("设", "单峰高斯"), ("忌", "先验偏移")),
             fit="整体平移"),
        dict(x=50, title="样本库参照", tc=dg.ORANGE, ec=dg.ORANGE,
             rows=(("存", "特征与标签"), ("算", "检索邻域"),
                   ("设", "邻域同类"), ("忌", "整体漂移")),
             fit="多峰分布"),
        dict(x=82, title="滑动平均参照", tc=dg.GREEN, ec=dg.GREEN,
             rows=(("存", "当前中心"), ("算", "一个向量"),
                   ("设", "变化较慢"), ("忌", "突变滞后")),
             fit="连续漂移"),
    ]

    for c in cols:
        x = c["x"]
        dg.box(ax, x, 62, 29, 62, text="", fc="white", ec=c["ec"], lw=1.0)
        dg.text(ax, x, 88.0, c["title"], size=9.2, color=c["tc"], bold=True)
        ax.plot([x - 12.6, x + 12.6], [66.0, 66.0], color="#DCE3EC", lw=0.9,
                zorder=2)
        for i, (lab, val) in enumerate(c["rows"]):
            y = 58.0 - i * 7.2
            dg.text(ax, x - 9.0, y, lab, size=7.8, color=dg.GREY, ha="left")
            dg.text(ax, x - 5.0, y, val, size=8.4, color=dg.INK, ha="left")
        dg.text(ax, x, 12, "适合 " + c["fit"], size=8.4, color=c["tc"])
        dg.arrow(ax, (x, 17.5), (x, 21.5), color=c["ec"], lw=0.8, mut=5)

    # 第一列：一个椭圆分布与中心点
    ax.add_patch(Ellipse((18, 74), 15, 9, facecolor=dg.BLUE_BG, edgecolor=dg.BLUE,
                         lw=0.8, ls=(0, (4, 3)), zorder=2))
    ax.scatter([18], [74], s=14, color=dg.INK, zorder=4)
    ax.scatter([26.5], [79.5], s=12, color=dg.RED, zorder=4)
    dg.line(ax, (18, 74), (26.5, 79.5), color=dg.RED, lw=0.7, ls=(0, (2, 2)))

    # 第二列：三簇散点
    rng = np.random.default_rng(7)
    for cx, cy in [(43, 76.5), (48.5, 71.0), (54.5, 77.5)]:
        pts = rng.normal(0, 1.05, (4, 2)) + np.array([cx, cy])
        ax.scatter(pts[:, 0], pts[:, 1], s=11, color=dg.ORANGE, zorder=4)
    dg.text(ax, 56.0, 68.0, "源特征库", size=7.2, color=dg.GREY, ha="left")

    # 第三列：拖尾点列
    for k, alpha in zip(range(4), [0.18, 0.38, 0.6, 0.85]):
        ax.scatter([72.5 + k * 3.0], [74 + k * 0.6], s=13, color=dg.GREEN,
                   alpha=alpha, zorder=4)
    ax.scatter([85.0], [75.8], s=16, color=dg.GREEN, zorder=5)
    dg.line(ax, (72.5, 74.0), (85.0, 75.8), color=dg.GREEN, lw=0.7,
            ls=(0, (2, 2)))
    dg.text(ax, 78.5, 69.5, "逐渐跟随", size=7.2, color=dg.GREY)

    dg.arrow(ax, (9, 22.0), (91, 22.0), color=dg.LINE, lw=1.0, mut=8)
    dg.text(ax, 50, 26.0, "存储、计算与检索成本递增", size=8.0,
            color=dg.GREY)
    dg.text(ax, 50, 6.0, "前两种指向源域，第三种只指向刚刚", size=8.0,
            color=dg.GREY)

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
