# -*- coding: utf-8 -*-
"""精通篇第 6 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch06"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 8.0)

    dg.box(ax, 12, 50, 20, 22, NL.join(["开始适应", "θ0"]), fc=dg.BLUE_BG,
           ec=dg.BLUE, tc=dg.BLUE, size=9.0, bold=True)

    # 上路
    dg.box(ax, 45, 78, 26, 14, "多步更新后落到退化解", fc="white", ec=dg.ORANGE,
           tc=dg.ORANGE, size=8.4)
    dg.box(ax, 45, 60, 26, 11, "预测压成 one-hot", fc=dg.ORANGE_BG,
           ec=dg.ORANGE, tc=dg.ORANGE, size=8.4)
    dg.arrow(ax, (22.4, 58), (31.6, 75), color=dg.ORANGE, lw=1.0)
    dg.arrow(ax, (45, 70.6), (45, 65.9), color=dg.ORANGE, lw=0.9)

    # 下路
    dg.box(ax, 45, 40, 26, 14, "小批统计量噪声", fc="white", ec=dg.RED, tc=dg.RED,
           size=8.4)
    dg.box(ax, 45, 24, 26, 11, "特征被逐层扭曲", fc=dg.RED_BG, ec=dg.RED,
           tc=dg.RED, size=8.4)
    dg.arrow(ax, (22.4, 42), (31.6, 40), color=dg.RED, lw=1.0)
    dg.arrow(ax, (45, 32.6), (45, 29.9), color=dg.RED, lw=0.9)

    dg.box(ax, 82, 50, 20, 18, "性能崩溃", fc=dg.RED_BG, ec=dg.RED, tc=dg.RED,
           size=9.4, bold=True)
    dg.arrow(ax, (58.4, 58), (71.6, 54), color=dg.ORANGE, lw=1.0)
    dg.arrow(ax, (58.4, 34), (71.6, 46), color=dg.RED, lw=1.0)

    dg.text(ax, 45, 8, "两条路径入口不同，终点相同", size=8.4, color=dg.GREY,
            style="italic")

    dg.save(fig, OUT / "fig01.png")




def fig02() -> None:
    import math

    fig, ax = dg.canvas(13.0, 8.6)

    # 坐标映射: x 为 log10(学习率), 从 -5 到 -2; y 为 log2(批大小), 从 0 到 8
    def mx(eta):
        return 16.0 + (math.log10(eta) + 5.0) / 3.0 * 78.0

    def my(bs):
        return 16.0 + math.log2(bs) / 8.0 * 68.0

    dg.line(ax, (16, 16), (95, 16), color=dg.LINE, lw=1.0)
    dg.line(ax, (16, 16), (16, 85), color=dg.LINE, lw=1.0)

    for e, lab in ((1e-5, "1e-5"), (1e-4, "1e-4"), (1e-3, "1e-3"), (1e-2, "1e-2")):
        dg.line(ax, (mx(e), 16), (mx(e), 14), color=dg.LINE, lw=0.8)
        dg.text(ax, mx(e), 11.6, lab, size=8.4, color=dg.GREY)
    for b in (1, 8, 64, 256):
        dg.line(ax, (14, my(b)), (16, my(b)), color=dg.LINE, lw=0.8)
        dg.text(ax, 10.2, my(b), str(b), size=8.4, color=dg.GREY)

    dg.text(ax, 56, 6.0, "学习率（对数刻度）", size=8.8, color=dg.INK)
    dg.text(ax, 5.0, 50, "批大小（对数刻度）", size=8.8, color=dg.INK, rotate=90)

    up_x, up_y, lo_x, lo_y = [], [], [], []
    for k in range(61):
        b = 2 ** (k / 7.5)
        eta_up = 2.0 / (1.2e3 * (1.0 + 0.15 * math.log2(b)))
        eta_lo = 2.0e-3 / math.sqrt(b)
        up_x.append(mx(eta_up)); up_y.append(my(b))
        lo_x.append(mx(eta_lo)); lo_y.append(my(b))

    band_y, band_top, band_bot = [], [], []
    for k in range(61):
        if lo_x[k] < up_x[k]:
            band_y.append(lo_y[k])
            band_top.append(up_x[k])
            band_bot.append(lo_x[k])
    ax.fill_betweenx(band_y, band_bot, band_top, color=dg.GREEN_BG, zorder=0)
    ax.plot(up_x, up_y, color=dg.RED, lw=1.2, zorder=3)
    ax.plot(lo_x, lo_y, color=dg.PURPLE, lw=1.2, zorder=3)

    dg.text(ax, 85, 74, "步长越过稳定界", size=8.6, color=dg.RED, bold=True)
    dg.text(ax, 85, 67, "损失与预测震荡", size=8.0, color=dg.RED)
    dg.text(ax, 40, 62, "噪声大于信号", size=8.6, color=dg.PURPLE, bold=True)
    dg.text(ax, 40, 55, "模型几乎不动", size=8.0, color=dg.PURPLE)
    dg.text(ax, 61.8, 58.5, "稳定域", size=9.0, color=dg.GREEN, bold=True)
    dg.arrow(ax, (61.4, 50), (67.6, 50), color=dg.GREEN, lw=1.0, mut=7,
             style="<|-|>")

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
