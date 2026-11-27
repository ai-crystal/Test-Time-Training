# -*- coding: utf-8 -*-
"""第 1 章插图。"""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

import diagram as dg

OUT = dg.root() / "books" / "beginner" / "images" / "ch01"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 8.2)

    ax.add_patch(Ellipse((32, 62), 42, 56, facecolor=dg.BLUE_BG,
                         edgecolor=dg.BLUE, lw=1.0, alpha=0.95, zorder=1))
    ax.add_patch(Ellipse((64, 21), 40, 27, facecolor=dg.ORANGE_BG,
                         edgecolor=dg.ORANGE, lw=1.0, ls=(0, (4, 2.5)),
                         alpha=0.95, zorder=1))

    xs = np.linspace(4, 97, 300)
    ys = 34 + 0.045 * (xs - 50) - 0.0038 * (xs - 50) ** 2
    ax.plot(xs, ys, color=dg.INK, lw=1.3, zorder=2)

    rng = np.random.default_rng(5)
    px = rng.normal(32, 8.5, 50)
    py = rng.normal(63, 12, 50)
    ax.scatter(px, py, s=11, color=dg.BLUE, alpha=0.8, linewidths=0, zorder=3)
    px = rng.normal(64, 8, 32)
    py = rng.normal(21, 5.4, 32)
    ax.scatter(px, py, s=11, color=dg.ORANGE, alpha=0.85, linewidths=0, zorder=3)

    for qx, qy in ((72, 13.5), (56, 12), (80, 17)):
        ax.scatter([qx], [qy], s=44, facecolor="none", edgecolor=dg.RED,
                   lw=1.0, zorder=4)

    dg.text(ax, 30, 94, "训练分布", size=9.4, color=dg.BLUE, bold=True)
    dg.text(ax, 78, 38, "部署分布", size=9.4, color=dg.ORANGE, bold=True)

    dg.arrow(ax, (41, 56), (57, 33), color=dg.GREY, lw=1.0, rad=-0.25)
    dg.text(ax, 47.5, 48, "分布偏移", size=8.4, color=dg.GREY, bbox=True)

    dg.text(ax, 4, 7.5, "训练时学到的决策边界", size=8.4, color=dg.INK, ha="left")
    dg.arrow(ax, (17, 11.5), (21, 27.5), color=dg.INK, lw=0.8, mut=4,
             ls=(0, (2, 2)))

    dg.text(ax, 95, 7, NL.join(["越界样本", "被判错"]), size=8.4, color=dg.RED,
            ha="right")

    dg.save(fig, OUT / "fig01.png")


def fig02() -> None:
    fig, ax = dg.canvas(13.0, 7.0)

    bar_y, bar_h = 85.0, 10.0
    segs = ((1, 37, "训练阶段", dg.BLUE, dg.BLUE_BG),
            (38, 61, "部署", dg.GREEN, dg.GREEN_BG),
            (62, 99, "运行阶段", dg.PURPLE, dg.PURPLE_BG))
    for x0, x1, name, color, bg in segs:
        dg.box(ax, (x0 + x1) / 2, bar_y, x1 - x0, bar_h, fc=bg, ec=color,
               radius=1.2)
        dg.text(ax, (x0 + x1) / 2, bar_y, name, size=9.2, color=color, bold=True)

    cols = (
        (19, dg.BLUE, "路线一", "在训练阶段解决",
         NL.join(["数据增强、域泛化、", "对抗鲁棒训练"])),
        (49.5, dg.GREEN, "路线二", "部署时做轻量修正",
         NL.join(["重估批归一化统计量，", "不改动权重"])),
        (80.5, dg.PURPLE, "路线三", "运行中继续训练",
         NL.join(["自监督损失加梯度更新，", "需要反向传播"])),
    )
    for x, color, tag, head, body in cols:
        dg.text(ax, x, 68, tag, size=8.4, color=color, bold=True)
        dg.text(ax, x, 58, head, size=9.2, color=dg.INK, bold=True)
        dg.text(ax, x, 42, body, size=8.8, color=dg.GREY)
        dg.arrow(ax, (x, bar_y - bar_h / 2 - 0.6), (x, 72.5), color=color, lw=1.0)

    dg.text(ax, 19, 15, "一次性完成，部署后不再变化", size=8.4, color=dg.GREY)
    dg.text(ax, 49.5, 15, "一次前向即可完成", size=8.4, color=dg.GREY)
    dg.text(ax, 80.5, 15, "每个样本都要反传", size=8.4, color=dg.GREY)

    dg.save(fig, OUT / "fig02.png")


def fig03() -> None:
    fig, ax = dg.canvas(13.0, 8.4)

    x0, w, y0, h = 13.0, 34.0, 18.0, 52.0

    def px(t):
        return x0 + t * w

    def py(v):
        return y0 + v * h

    dg.line(ax, (x0, y0), (x0 + w, y0), color=dg.LINE, lw=1.0)
    dg.line(ax, (x0, y0), (x0, y0 + h), color=dg.LINE, lw=1.0)
    for t, lab in ((0.0, "0"), (0.5, "0.5"), (1.0, "1")):
        dg.line(ax, (px(t), y0), (px(t), y0 - 1.4), color=dg.LINE, lw=0.9)
        dg.text(ax, px(t), y0 - 4.6, lab, size=8.0, color=dg.GREY)
    for v, lab in ((0.0, "0"), (0.5, "0.5"), (1.0, "1")):
        dg.line(ax, (x0, py(v)), (x0 - 1.4, py(v)), color=dg.LINE, lw=0.9)
        dg.text(ax, x0 - 3.0, py(v), lab, size=8.0, color=dg.GREY, ha="right")
    dg.text(ax, x0 + w / 2, 8.0, "偏移强度", size=8.4, color=dg.GREY)
    dg.text(ax, 5.2, y0 + h / 2, "归一化数值", size=8.4, color=dg.GREY, rotate=90)

    ts = np.linspace(0.0, 1.0, 200)
    risk = 1.0 / (1.0 + np.exp(-9.0 * (ts - 0.52)))
    risk = (risk - risk[0]) / (risk[-1] - risk[0])
    curves = (
        (0.86 * ts, dg.GREEN, "Wasserstein 距离"),
        (0.60 * ts ** 2, dg.BLUE, "MMD 平方"),
        (0.95 * ts ** 4, dg.PURPLE, "KL 散度"),
    )
    for vs, color, _ in curves:
        ax.plot(px(ts), py(vs), color=color, lw=1.5, zorder=3)
    ax.plot(px(ts), py(risk), color=dg.RED, lw=1.5, ls=(0, (4, 2.5)), zorder=3)

    for i, (_, color, name) in enumerate(curves):
        yy = 90.0 - i * 4.6
        dg.line(ax, (14.0, yy), (19.0, yy), color=color, lw=1.8)
        dg.text(ax, 20.2, yy, name, size=8.2, color=dg.INK, ha="left")
    yy = 90.0 - 3 * 4.6
    dg.line(ax, (14.0, yy), (19.0, yy), color=dg.RED, lw=1.8, ls=(0, (4, 2.5)))
    dg.text(ax, 20.2, yy, "真实风险（看不到）", size=8.2, color=dg.RED,
            ha="left")

    # 右：四个场景的排序对照
    gx0, gw, gy0, gh = 57.0, 39.0, 18.0, 52.0
    dg.line(ax, (gx0, gy0), (gx0 + gw, gy0), color=dg.LINE, lw=1.0)
    dg.text(ax, gx0 + gw / 2, 8.0, "四个部署场景", size=8.4, color=dg.GREY)

    cases = (("A", 0.35, 0.18), ("B", 0.82, 0.30), ("C", 0.58, 0.86),
             ("D", 0.92, 0.44))
    step = gw / 4.0
    for i, (name, metric, rk) in enumerate(cases):
        cx = gx0 + step * (i + 0.5)
        for dx, val, color in ((-2.3, metric, dg.BLUE), (2.3, rk, dg.RED)):
            top = gy0 + val * gh
            dg.box(ax, cx + dx, (gy0 + top) / 2, 3.8, top - gy0, fc=color,
                   ec=color, radius=0.6, lw=0.6)
            dg.text(ax, cx + dx, top + 3.4, "%.2f" % val, size=7.8, color=color)
        dg.text(ax, cx, gy0 - 4.6, name, size=8.4, color=dg.INK)

    dg.line(ax, (59.0, 76.0), (64.0, 76.0), color=dg.BLUE, lw=1.8)
    dg.text(ax, 65.2, 76.0, "度量值", size=8.2, color=dg.INK, ha="left")
    dg.line(ax, (78.0, 76.0), (83.0, 76.0), color=dg.RED, lw=1.8)
    dg.text(ax, 84.2, 76.0, "风险差距", size=8.2, color=dg.INK, ha="left")

    dg.text(ax, gx0 + gw / 2, 85.0, "度量排序不等于风险排序", size=9.2,
            color=dg.INK, bold=True)

    ax.set_ylim(4.5, 93.5)
    dg.save(fig, OUT / "fig03.png")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
