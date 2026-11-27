# -*- coding: utf-8 -*-
"""第 3 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "beginner" / "images" / "ch03"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 6.6)

    xs = (9.5, 30, 50.5, 71, 90.5)
    titles = ("输入", "目标函数", "更新方式", "可更新对象", "预测")
    notes = ("一个样本\n或一小批", "无标签损失\n自监督构造", "步数、学习率\n批大小", "全部权重\n某一子集", "用更新后的\n参数输出")
    colors = ((dg.GREY, "white"), (dg.ORANGE, dg.ORANGE_BG), (dg.BLUE, dg.BLUE_BG),
              (dg.PURPLE, dg.PURPLE_BG), (dg.GREY, "white"))

    for x, title, note, (c, bg) in zip(xs, titles, notes, colors):
        dg.box(ax, x, 68, 16.5, 13, title, fc=bg, ec=c, tc=c if c != dg.GREY else dg.INK,
               size=9.4, bold=True)
        dg.text(ax, x, 42, note, size=8.2, color=dg.GREY)

    for i in range(4):
        dg.arrow(ax, (xs[i] + 8.4, 68), (xs[i + 1] - 8.4, 68), color=dg.GREY, lw=1.0)

    dg.arrow(ax, (71, 29), (50.5, 29), color=dg.BLUE, lw=0.9, rad=-0.16,
             ls=(0, (4, 2.5)))
    dg.text(ax, 60.5, 17, "状态保留则进入下一批", size=8.2, color=dg.BLUE)

    dg.text(ax, 50.5, 4, "四者可以独立选择，组合决定方法的性格", size=8.4,
            color=dg.GREY)

    dg.save(fig, OUT / "fig01.png")


def fig02() -> None:
    fig = plt.figure(figsize=(13.0 / 2.54, 8.4 / 2.54), dpi=300)
    ax = fig.add_axes([0.13, 0.13, 0.84, 0.80])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(dg.LINE)
    ax.set_xticks([])
    ax.set_yticks([])

    ax.axhline(50, color="#E2E8F0", lw=0.8, ls=(0, (4, 3)))
    ax.axvline(50, color="#E2E8F0", lw=0.8, ls=(0, (4, 3)))

    ax.annotate("", xy=(100, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=dg.GREY, lw=0.9,
                                shrinkA=0, shrinkB=0))
    ax.annotate("", xy=(0, 100), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=dg.GREY, lw=0.9,
                                shrinkA=0, shrinkB=0))
    ax.text(50, -9, "动手的时机　训练阶段 → 推理阶段", fontsize=8.6,
            color=dg.GREY, ha="center")
    fig.text(0.048, 0.52, "是否改变参数　不改 → 改", fontsize=8.4, color=dg.GREY,
             ha="center", va="center", rotation=90)

    pts = (
        (16, 84, "域泛化", dg.BLUE, "right"),
        (28, 60, "数据增强", dg.BLUE, "right"),
        (38, 30, "鲁棒训练", dg.BLUE, "right"),
        (64, 26, "重估归一化统计", dg.GREEN, "left"),
        (60, 54, "熵最小化 TTA", dg.GREEN, "left"),
        (83, 15, "测试时计算", dg.GREY, "right"),
        (74, 70, "逐样本 TTT", dg.PURPLE, "left"),
        (84, 91, "TTT 层", dg.PURPLE, "left"),
        (46, 78, "元学习", dg.GREY, "right"),
    )
    for x, y, label, color, side in pts:
        ax.scatter([x], [y], s=26, color=color, zorder=4)
        dx = 3 if side == "left" else -3
        ax.text(x + dx, y, label, fontsize=8.2, color=color, va="center",
                ha="left" if side == "left" else "right")

    dg.save(fig, OUT / "fig02.png")


def fig03() -> None:
    fig, ax = dg.canvas(13.0, 7.0)

    cols = (
        (17, dg.BLUE, dg.BLUE_BG, "逐样本",
         ("一个样本 x", "复制权重后更新", "预测后还原参数"), "样本之间没有记忆"),
        (50, dg.ORANGE, dg.ORANGE_BG, "在线",
         ("一个批 x_t", "承接上批后更新", "预测后保留状态"), "参数沿数据流单向传递"),
        (83, dg.GREEN, dg.GREEN_BG, "离线",
         ("整个测试集", "扫一遍求全局量", "多遍优化后预测"), "可以回看，包括未来样本"),
    )
    ys = (80, 55, 30)

    for x, c, bg, title, labels, note in cols:
        dg.group(ax, x, 53, 30, 86)
        dg.text(ax, x, 90, title, size=9.6, color=c, bold=True)
        for y, t in zip(ys, labels):
            dg.box(ax, x, y, 24, 12, t, fc=bg, ec=c, tc=dg.INK, size=8.2)
        dg.arrow(ax, (x, ys[0] - 6.0), (x, ys[1] + 6.0), color=c, lw=1.0)
        dg.arrow(ax, (x, ys[1] - 6.0), (x, ys[2] + 6.0), color=c, lw=1.0)
        dg.text(ax, x, 17, note, size=7.6, color=dg.GREY)

    dg.text(ax, 50, 4, "三种协议允许的信息量依次增加，数字不能横向比较", size=7.8,
            color=dg.INK)

    dg.save(fig, OUT / "fig03.png")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
