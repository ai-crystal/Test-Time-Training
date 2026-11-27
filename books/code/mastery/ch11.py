# -*- coding: utf-8 -*-
"""精通篇第 11 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch11"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 8.0)

    dg.text(ax, 50, 94, "数据到达方式", size=8.8, color=dg.INK, bold=True)
    arr = ("逐样本", "在线批", "离线全集")
    for i, name in enumerate(arr):
        dg.box(ax, 30 + i * 20, 84, 18, 9, name, fc=dg.BLUE_BG, ec=dg.BLUE,
               tc=dg.BLUE, size=8.4)

    dg.text(ax, 6, 50, NL.join(["场景", "是否切换"]), size=8.2, color=dg.INK,
            bold=True)
    dg.box(ax, 6, 34, 9, 12, "静态", fc=dg.GREEN_BG, ec=dg.GREEN, tc=dg.GREEN,
           size=8.0)
    dg.box(ax, 6, 16, 9, 12, "多域", fc=dg.ORANGE_BG, ec=dg.ORANGE,
           tc=dg.ORANGE, size=8.0)

    cells = (("逐样本适应", "逐域轮换"),
             ("在线持续适应", "持续多域适应"),
             ("离线全体适应", "分域离线评估"))
    for i, name in enumerate(arr):
        x = 30 + i * 20
        for (y, color, bg, tag) in ((34, dg.GREEN, dg.GREEN_BG, cells[i][0]),
                                    (16, dg.ORANGE, dg.ORANGE_BG, cells[i][1])):
            dg.box(ax, x, y, 18, 12, tag, fc=bg, ec=color, tc=color, size=7.4)
        dg.arrow(ax, (x, 79.2), (x, 40.8), color=dg.GREY, lw=0.9)
        dg.arrow(ax, (10.8, 34), (20.8, 34), color=dg.GREEN, lw=0.8)
        dg.arrow(ax, (10.8, 16), (20.8, 16), color=dg.ORANGE, lw=0.8)

    dg.text(ax, 50, 5, "论文不说明落在哪一格时，默认它落在最宽松的一格", size=8.4,
            color=dg.GREY, style="italic")

    dg.save(fig, OUT / "fig01.png")


def fig02() -> None:
    fig, ax = dg.canvas(13.0, 8.4)

    cols = (("到达", 39), ("重置", 51), ("预热", 63), ("多域", 75))
    for name, x in cols:
        dg.text(ax, x, 92, name, size=8.0, color=dg.INK, bold=True)
    dg.text(ax, 89.5, 92, "宽松度", size=8.0, color=dg.INK, bold=True)
    dg.text(ax, 15, 92, "协议组合", size=8.0, color=dg.INK, bold=True)

    rows = (
        ("逐样本 批=1", "1", "是", "否", "否", 1, dg.GREY, "white"),
        ("在线批 64 重置", "64", "是", "否", "否", 4, dg.GREY, "white"),
        ("在线批 64 不重置", "64", "否", "否", "否", 6, dg.BLUE, dg.BLUE_BG),
        ("离线全集 预热", "全量", "是", "是", "是", 9, dg.GREY, "white"),
        ("离线全集 标签选模", "全量", "是", "是", "是", 15, dg.RED, dg.RED_BG),
    )

    ys = (76, 62, 48, 34, 20)
    for (label, a1, a2, a3, a4, bw, color, bg), y in zip(rows, ys):
        dg.box(ax, 15, y, 26, 10, label, fc=bg, ec=color, tc=color, size=7.8)
        for (val, (_, x)) in zip((a1, a2, a3, a4), cols):
            dg.box(ax, x, y, 9.5, 10, val, fc="white", ec=color, tc=color,
                   size=7.8)
        dg.box(ax, 89.5, y, 15, 4.4, "", fc=dg.BG, ec="#D5DCE5", lw=0.6,
               radius=0.9)
        if bw:
            dg.box(ax, 82 + bw / 2, y, bw, 4.4, "", fc=color, ec=color,
                   lw=0.6, radius=0.9, zorder=3)

    dg.text(ax, 89.5, 13.6, "不可比", size=7.2, color=dg.RED)
    dg.text(ax, 50, 6.5,
            "自上而下逐行放宽；格子填得越满，数字越好看，横向可比性越差",
            size=8.0, color=dg.GREY)

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
