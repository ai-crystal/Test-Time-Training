# -*- coding: utf-8 -*-
"""绘图公共组件：所有示意图都基于它生成，保证风格统一。

坐标约定：x、y 都是画布宽高的百分比（0 到 100），字号是印刷尺寸的点数。
默认画布宽度等于正文栏宽（13 cm），所以图里的 9pt 字在纸上就是 9pt，
不会因为缩放变得看不清。
"""

from __future__ import annotations

import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

plt.rcParams["font.sans-serif"] = [
    "Microsoft YaHei",
    "Noto Sans SC",
    "SimHei",
    "DengXian",
    "DejaVu Sans",
]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "white"
plt.rcParams["savefig.facecolor"] = "white"

# 配色
INK = "#1F2937"
GREY = "#5F6B7A"
LINE = "#9AA5B1"
BG = "#F3F6FA"
BLUE = "#2E6BB0"
BLUE_BG = "#E8F0FA"
ORANGE = "#B96C18"
ORANGE_BG = "#FBF0DF"
GREEN = "#2F7A56"
GREEN_BG = "#E6F2EA"
RED = "#B2433A"
RED_BG = "#FAEAE8"
PURPLE = "#6A4FA3"
PURPLE_BG = "#EFEAFA"

TEXT_W_CM = 13.0


def canvas(width_cm: float = TEXT_W_CM, height_cm: float = 7.0, dpi: int = 300):
    """新建画布，返回 (fig, ax)。坐标系 0..100。"""
    fig = plt.figure(figsize=(width_cm / 2.54, height_cm / 2.54), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    return fig, ax


def box(
    ax,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str = "",
    fc: str = "white",
    ec: str = LINE,
    tc: str = INK,
    size: float = 9.2,
    bold: bool = False,
    radius: float = 1.6,
    lw: float = 1.0,
    wrap: int = 0,
    align: str = "center",
    ls: str = "-",
    zorder: int = 2,
):
    """画圆角矩形，中心在 (x, y)，w、h 为百分比。"""
    patch = FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        linewidth=lw,
        edgecolor=ec,
        facecolor=fc,
        linestyle=ls,
        zorder=zorder,
    )
    ax.add_patch(patch)
    if text:
        if wrap:
            lines = []
            for para in text.split("\n"):
                lines.extend(textwrap.wrap(para, wrap) or [""])
            text = "\n".join(lines)
        ax.text(
            x,
            y,
            text,
            ha=align,
            va="center",
            fontsize=size,
            color=tc,
            fontweight="bold" if bold else "normal",
            linespacing=1.55,
            zorder=zorder + 1,
            multialignment="center" if align == "center" else align,
        )
    return patch


def text(ax, x, y, s, size=9.2, color=INK, bold=False, ha="center", va="center",
         style="normal", rotate=0, zorder=5, wrap=0, bbox=False):
    if wrap:
        s = "\n".join(textwrap.wrap(s, wrap))
    kw = dict(boxstyle="round,pad=0.25", fc="white", ec="none") if bbox else None
    return ax.text(x, y, s, ha=ha, va=va, fontsize=size, color=color,
                   fontweight="bold" if bold else "normal", style=style,
                   rotation=rotate, linespacing=1.55, zorder=zorder,
                   multialignment="center", bbox=kw)


def arrow(ax, p0, p1, color=GREY, lw=1.0, style="-|>", rad=0.0, ls="-",
          shrink=2, zorder=3, mut=7, label="", lsize=8.4, loff=(0, 0)):
    """从 p0 指向 p1 的箭头。"""
    a = FancyArrowPatch(
        p0,
        p1,
        arrowstyle=style,
        mutation_scale=mut,
        linewidth=lw,
        color=color,
        linestyle=ls,
        connectionstyle=f"arc3,rad={rad}",
        shrinkA=shrink,
        shrinkB=shrink,
        zorder=zorder,
    )
    ax.add_patch(a)
    if label:
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        ax.text(mx + loff[0], my + loff[1], label, ha="center", va="center",
                fontsize=lsize, color=color, zorder=zorder + 1,
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none"))
    return a


def line(ax, p0, p1, color=LINE, lw=0.9, ls="-", zorder=1):
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=color, lw=lw, ls=ls,
            zorder=zorder, solid_capstyle="round")


def group(ax, x, y, w, h, title="", fc="#FAFBFD", ec="#C9D2DD", size=8.4,
          radius=2.0, tc=GREY, dashed=True):
    """虚线大框，用于把若干元素圈在一起。"""
    patch = FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        linewidth=0.9,
        edgecolor=ec,
        facecolor=fc,
        linestyle=(0, (4, 3)) if dashed else "-",
        zorder=0,
    )
    ax.add_patch(patch)
    if title:
        ax.text(x - w / 2 + 2, y + h / 2 - 4.5, title, ha="left", va="center",
                fontsize=size, color=tc, zorder=1)


def save(fig, path: str | Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=fig.dpi, bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    print(f"  -> {path}")


def root() -> Path:
    return Path(__file__).resolve().parents[3]
