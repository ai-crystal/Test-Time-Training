#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""从 E:/Study/0-logo 里的高清背景图生成竖版封面与封底。

    python books/code/common/make_cover.py
"""

from pathlib import Path

from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[3]
SRC = Path("E:/Study/0-logo")
OUT = ROOT / "books" / "common"

W, H = 1240, 1754  # A4 @150dpi


def cover_fit(img: Image.Image, size: tuple[int, int]) -> Image.Image:
    w, h = size
    scale = max(w / img.width, h / img.height)
    nw, nh = int(img.width * scale + 0.5), int(img.height * scale + 0.5)
    img = img.resize((nw, nh), Image.LANCZOS)
    left = (nw - w) // 2
    top = (nh - h) // 2
    return img.crop((left, top, left + w, top + h))


def gradient(size: tuple[int, int], top_alpha: int, bottom_alpha: int,
             start: float, end: float, color: tuple[int, int, int]) -> Image.Image:
    w, h = size
    grad = Image.new("L", (1, h))
    px = grad.load()
    for y in range(h):
        t = y / max(h - 1, 1)
        if t <= start:
            a = top_alpha
        elif t >= end:
            a = bottom_alpha
        else:
            k = (t - start) / (end - start)
            k = k * k * (3 - 2 * k)
            a = int(top_alpha + (bottom_alpha - top_alpha) * k)
        px[0, y] = max(0, min(255, a))
    alpha = grad.resize((w, h), Image.BILINEAR)
    layer = Image.new("RGB", (w, h), color)
    return layer, alpha


def make(src_name: str, dst_name: str, dark_top: int, dark_bottom: int,
         start: float, end: float) -> None:
    src = Image.open(SRC / src_name).convert("RGB")
    base = cover_fit(src, (W, H))
    base = base.filter(ImageFilter.GaussianBlur(0.4))
    layer, alpha = gradient((W, H), dark_top, dark_bottom, start, end, (8, 12, 26))
    out = Image.composite(layer, base, alpha)
    out.save(OUT / dst_name, quality=92, subsampling=1)
    print(f"{dst_name}: {out.size}")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    make("logo1.png", "cover-beginner.jpg", 46, 188, 0.10, 0.62)
    make("logo4.png", "cover-mastery.jpg", 46, 192, 0.08, 0.60)
    make("logo7.png", "back.jpg", 120, 176, 0.02, 0.55)


if __name__ == "__main__":
    main()
