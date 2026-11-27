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


def fig02() -> None:
    fig, ax = dg.canvas(13.0, 8.4)

    panels = (
        (17, "（a）无约束", dg.RED, True,
         NL.join(["熵最小化把整批一起", "推走，轨迹径直出界"]),
         [(7.9, 42), (12.8, 50), (14.2, 62), (15.7, 70.5)]),
        (50, "（b）加参数拉力", dg.GREEN, False,
         NL.join(["拉力把轨迹弯回来，", "停在域内较平处"]),
         [(40.9, 42), (50, 44), (54, 54), (51, 62), (47.5, 60)]),
        (83, "（c）加样本门控", dg.BLUE, False,
         NL.join(["只沿可靠样本的方向", "走，步数最少"]),
         [(73.9, 42), (78, 47), (78.5, 57)]),
    )

    for cx, head, color, reached, desc, pts in panels:
        dg.group(ax, cx, 52, 26, 38, title="安全域", tc=dg.GREY)
        if reached:
            dg.box(ax, cx, 84, 18, 9, "塌缩解", fc=dg.RED_BG, ec=dg.RED,
                   tc=dg.RED, size=8.4)
        else:
            dg.box(ax, cx, 84, 18, 9, "塌缩解", fc="white", ec=dg.GREY,
                   tc=dg.GREY, size=8.4, ls=(0, (3, 2)))
        dg.text(ax, cx, 94, head, size=9.2, color=color, bold=True)
        dg.text(ax, cx, 25, desc, size=8.4, color=dg.INK)
        dg.text(ax, cx, 18, "", size=8.4)

    # 三个起点
    for cx in (17, 50, 83):
        ax.plot([cx - 9], [42], marker="o", ms=3.6, color=dg.INK, zorder=6)
        dg.text(ax, cx - 9, 36.4, "起点", size=8.0, color=dg.GREY)

    # (a) 径直出界
    xs = [p[0] for p in panels[0][5]]
    ys = [p[1] for p in panels[0][5]]
    ax.plot(xs, ys, color=dg.RED, lw=1.1, zorder=4)
    dg.arrow(ax, (xs[-1], ys[-1]), (16.6, 79.0), color=dg.RED, lw=1.1, mut=9,
             ls=(0, (4, 2)))

    # (b) 弯回来，终点在域内
    xs = [p[0] for p in panels[1][5]]
    ys = [p[1] for p in panels[1][5]]
    ax.plot(xs, ys, color=dg.GREEN, lw=1.1, zorder=4)
    ax.plot([xs[-1]], [ys[-1]], marker="o", ms=3.6, color=dg.GREEN, zorder=6)
    dg.text(ax, 43.6, 56.2, "平坦解", size=8.0, color=dg.GREEN)

    # (c) 短路径
    xs = [p[0] for p in panels[2][5]]
    ys = [p[1] for p in panels[2][5]]
    ax.plot(xs, ys, color=dg.BLUE, lw=1.1, zorder=4)
    ax.plot([xs[-1]], [ys[-1]], marker="o", ms=3.6, color=dg.BLUE, zorder=6)
    dg.text(ax, 86.6, 50.0, "停在此处", size=8.0, color=dg.BLUE)
    dg.arrow(ax, (84.6, 51.6), (80.0, 55.4), color=dg.BLUE, lw=0.8, mut=6)

    dg.text(ax, 50, 7, "三个面板共用同一安全域与同一起点，差别只在施加了哪一种约束",
            size=8.4, color=dg.GREY, style="italic")

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
