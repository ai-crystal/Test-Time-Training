# -*- coding: utf-8 -*-
"""精通篇第 9 章插图。"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "common"))
import matplotlib.pyplot as plt

import diagram as dg

OUT = dg.root() / "books" / "mastery" / "images" / "ch09"
NL = "\n"


def fig01() -> None:
    fig, ax = dg.canvas(13.0, 8.0)

    # 图块网格
    dg.text(ax, 16, 90, "图块序列", size=8.6, color=dg.GREY)
    for r in range(3):
        for c in range(3):
            dg.box(ax, 9 + c * 7, 78 - r * 7, 5.6, 5.6, "", fc=dg.BLUE_BG,
                   ec=dg.BLUE, radius=0.6)

    dg.box(ax, 46, 70, 24, 22, NL.join(["二维分块", "每块一次更新"]),
           fc=dg.GREEN_BG, ec=dg.GREEN, tc=dg.GREEN, size=8.8)
    dg.arrow(ax, (26, 74), (33.6, 70), color=dg.GREY, lw=1.0)

    dg.box(ax, 46, 36, 24, 16, NL.join(["内层卷积模型", "f(W)"]),
           fc=dg.PURPLE_BG, ec=dg.PURPLE, tc=dg.PURPLE, size=8.8)
    dg.arrow(ax, (46, 58.6), (46, 44.4), color=dg.GREEN, lw=1.0)

    dg.box(ax, 82, 60, 18, 14, "输出特征", fc="white", ec=dg.LINE, size=8.8)
    dg.arrow(ax, (58.4, 58), (72.6, 60), color=dg.GREY, lw=1.0)
    dg.box(ax, 82, 34, 18, 12, "写回快权重", fc=dg.ORANGE_BG, ec=dg.ORANGE,
           tc=dg.ORANGE, size=8.4)
    dg.arrow(ax, (58.4, 33), (72.6, 34), color=dg.ORANGE, lw=1.0, rad=-0.1,
             label="残差", lsize=7.8, loff=(0, 4.2))

    dg.text(ax, 46, 14, "块内并行，块间串行；块边界处可加重叠以保持邻域连续", size=8.2,
            color=dg.GREY)

    dg.save(fig, OUT / "fig01.png")


def fig02() -> None:
    """三种分块切法的对比：一维切分、二维不重叠、二维重叠。"""
    fig, ax = dg.canvas(13.0, 8.0)

    cw, ch = 3.0, 4.87         # 图块宽高（两个方向的单位长度不同，视觉上近似正方）
    y_top = 77.0
    centers = [17.0, 50.0, 83.0]
    titles = ["按行一维切分", "二维不重叠", "二维重叠"]
    caps = [NL.join(["同色为一段", "切点落在行中间"]),
            NL.join(["块内邻域完整", "接缝靠权重传递"]),
            NL.join(["块间重叠两格", "重叠处颜色更深"])]
    fills = ["#E8F0FA", "#E6F2EA", "#FBF0DF", "#EFEAFA"]

    for cx, title, cap in zip(centers, titles, caps):
        dg.text(ax, cx, 87.0, title, size=9.0, color=dg.INK, bold=True)
        dg.text(ax, cx, 36.0, cap, size=8.2, color=dg.GREY)
        x0 = cx - 3 * cw
        for r in range(6):
            for c in range(6):
                y = y_top - (r + 1) * ch
                dg.box(ax, x0 + c * cw + cw / 2, y + ch / 2, cw, ch, "",
                       fc="white", ec="#D6DEE8", lw=0.5, radius=0.25)

    # 左图：一维切分，四段按行优先着色
    cx = centers[0]
    x0 = cx - 3 * cw
    for r in range(6):
        for c in range(6):
            seg = (r * 6 + c) // 9
            y = y_top - (r + 1) * ch
            dg.box(ax, x0 + c * cw + cw / 2, y + ch / 2, cw, ch, "",
                   fc=fills[seg], ec="#D6DEE8", lw=0.4, radius=0.25)
    # 切点路径：行优先顺序下第九个图块之后，切点横穿第二行
    y1 = y_top - ch
    y2 = y_top - 2 * ch
    dg.line(ax, (x0, y1), (x0 + 3 * cw, y1), color=dg.RED, lw=1.4,
            ls=(0, (3, 2)), zorder=6)
    dg.line(ax, (x0 + 3 * cw, y1), (x0 + 3 * cw, y2), color=dg.RED, lw=1.4,
            ls=(0, (3, 2)), zorder=6)
    dg.line(ax, (x0 + 3 * cw, y2), (x0 + 6 * cw, y2), color=dg.RED, lw=1.4,
            ls=(0, (3, 2)), zorder=6)
    dg.text(ax, x0 + 6 * cw + 1.0, y2, "切点", size=7.8, color=dg.RED,
            ha="left")

    # 中图：二维不重叠，四块 3x3
    cx = centers[1]
    x0 = cx - 3 * cw
    for br in (0, 3):
        for bc in (0, 3):
            dg.box(ax, x0 + bc * cw + 1.5 * cw, y_top - (br + 3) * ch + 1.5 * ch,
                   3 * cw, 3 * ch, "", fc="#E6F2EA", ec=dg.GREEN, lw=1.1,
                   radius=0.4, zorder=4)

    # 右图：二维重叠，四块 4x4，步长 2，重叠两行两列
    cx = centers[2]
    x0 = cx - 3 * cw
    for br in (0, 2):
        for bc in (0, 2):
            dg.box(ax, x0 + bc * cw + 2 * cw, y_top - (br + 4) * ch + 2 * ch,
                   4 * cw, 4 * ch, "", fc="#F5DFBC66", ec=dg.ORANGE, lw=1.1,
                   radius=0.4, zorder=4)

    dg.line(ax, (4, 20.0), (96, 20.0), color="#E2E8F0", lw=0.8, ls=(0, (4, 3)))
    dg.text(ax, 50, 12.0, "三种切法的块数相同，被拆开的邻域数量不同", size=8.2,
            color=dg.GREY)

    dg.save(fig, OUT / "fig02.png")


if __name__ == "__main__":
    fig01()
    fig02()
