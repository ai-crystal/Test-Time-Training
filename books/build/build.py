#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Build one volume: markdown -> typst -> pdf.

Usage:
    python books/build/build.py --book books/beginner
    python books/build/build.py --book books/beginner --keep
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TMP_ROOT = ROOT / "_private" / "build_tmp"


def log(msg: str) -> None:
    print(msg, flush=True)


# --------------------------------------------------------------------------
# markdown -> typst
# --------------------------------------------------------------------------

def md_to_typst(text: str, src: Path) -> str:
    import pypandoc

    text = text.replace(chr(13) + chr(10), chr(10)).replace(chr(13), chr(10))

    # 图片路径：章节里的 ../images/ 在构建目录中变成 images/
    text = text.replace("](../images/", "](images/")
    text = text.replace('src="../images/', 'src="images/')

    out = pypandoc.convert_text(
        text,
        "typst",
        format="markdown+tex_math_dollars+pipe_tables+footnotes-smart-raw_html",
        extra_args=["--wrap=none"],
    )
    # pandoc 偶尔给出 typst 不认的符号修饰符
    out = out.replace("epsilon.alt", "epsilon")
    out = out.replace("phi.alt", "phi")
    out = out.replace("arrow.l", "arrow.r")
    out = out.replace("tilde.op", "tilde")
    out = out.replace("dot.circle", "dot")
    out = out.replace("dot.op", "dot")

    # pandoc 有时会插入空标签，清掉
    out = re.sub(r"<[a-z0-9\-]+>\s*$", "", out, flags=re.M)
    return out


def collect_meta(book_dir: Path) -> tuple[dict, list[dict]]:
    meta = json.loads((book_dir / "book.json").read_text(encoding="utf-8"))
    structure = json.loads((book_dir / "structure.json").read_text(encoding="utf-8"))
    return meta, structure["sections"]


# --------------------------------------------------------------------------
# typst 模板
# --------------------------------------------------------------------------

PREAMBLE = r"""
#set document(
  title: __TITLE__,
  author: __AUTHOR__,
  date: none,
  keywords: (__KEYWORDS__),
)

#let accent = rgb("__ACCENT__")
#let accent-soft = rgb("__ACCENT_SOFT__")
#let body-font = ("Noto Serif SC", "SimSun")
#let head-font = ("Noto Sans SC", "Microsoft YaHei")
#let mono-font = ("Consolas", "Noto Sans SC")

#set page(
  paper: "a4",
  margin: (x: 2.35cm, top: 2.45cm, bottom: 2.3cm),
  numbering: "1",
  header: context {
    let p = counter(page).get().first()
    if p > 0 {
      align(right)[
        #text(font: head-font, size: 8pt, fill: luma(140))[__RUNNING__]
        #v(-8pt)
        #line(length: 100%, stroke: 0.4pt + luma(205))
      ]
    }
  },
  footer: context {
    let p = counter(page).get().first()
    if p > 0 {
      align(center)[#text(font: head-font, size: 9pt, fill: luma(110))[#p]]
    }
  },
)

#set text(font: body-font, size: 10.5pt, lang: "zh", region: "cn", hyphenate: false)
#set par(
  justify: true,
  leading: 0.88em,
  spacing: 0.82em,
  first-line-indent: (amount: 2em, all: true),
)
#set list(indent: 1.3em, spacing: 0.55em, marker: ([·], [–]))
#set enum(indent: 1.3em, spacing: 0.55em, numbering: n => [#n.])
#set terms(indent: 1.5em)

#set heading(numbering: none, bookmarked: true)
#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  block(above: 0.6em, below: 1.5em, width: 100%)[
    #text(font: head-font, size: 19pt, weight: "bold", fill: rgb(28, 32, 44))[#it.body]
    #v(2pt)
    #line(length: 100%, stroke: 1.6pt + accent)
    #v(-2pt)
    #line(length: 26%, stroke: 0.8pt + accent-soft)
  ]
}
#show heading.where(level: 2): it => block(above: 1.45em, below: 0.7em, width: 100%)[
  #text(font: head-font, size: 13.2pt, weight: "bold", fill: rgb(38, 46, 62))[#it.body]
]
#show heading.where(level: 3): it => block(above: 1.15em, below: 0.55em, width: 100%)[
  #text(font: head-font, size: 11.2pt, weight: "bold", fill: rgb(58, 66, 82))[#it.body]
]

#show quote.where(block: true): it => block(
  width: 100%,
  above: 1em,
  below: 1em,
  inset: (left: 11pt, right: 6pt, y: 7pt),
  stroke: (left: 2.4pt + accent),
  fill: accent-soft,
  it.body,
)

#set raw(theme: none)
#show raw: set text(font: mono-font, size: 8.9pt, lang: "en")
#show raw.where(block: true): it => {
  set par(leading: 0.62em, spacing: 0em, first-line-indent: 0em, justify: false)
  block(
    width: 100%,
    fill: luma(248),
    stroke: 0.4pt + luma(214),
    radius: 2pt,
    inset: (x: 9pt, y: 7pt),
    above: 1em,
    below: 1em,
    it,
  )
}
#show raw.where(block: false): it => box(
  fill: luma(242),
  inset: (x: 3pt, y: 0pt),
  outset: (y: 1.2pt),
  radius: 2pt,
  it,
)

#set table(
  stroke: 0.45pt + luma(182),
  inset: (x: 7pt, y: 4.5pt),
  fill: (x, y) => if y == 0 { luma(238) } else { none },
)
#show table.cell.where(y: 0): set text(font: head-font, weight: "bold", size: 9.6pt)
#show table: set text(size: 9.6pt)
#show figure.where(kind: table): set figure.caption(separator: [　])

#set figure(numbering: none)
#show figure: set block(above: 1.1em, below: 1.3em)
#show figure.caption: set text(font: head-font, size: 9pt, fill: luma(72))
#show figure.caption: it => align(center, it)

#show link: set text(fill: rgb("__ACCENT__"))

#set math.equation(numbering: none)
#show math.equation.where(block: true): set block(above: 1em, below: 1em)
#show math.equation: set text(font: ("New Computer Modern Math", "Noto Serif SC"))

__COVER__
"""

COVER = r"""
#page(paper: "a4", margin: 0pt, numbering: none, header: none, footer: none)[
  #place(top + left, image("__COVER_IMG__", width: 100%, height: 100%, fit: "cover"))
  #place(
    left + top,
    dx: 2.0cm,
    dy: 20.2cm,
    block(width: 15.6cm)[
      #text(font: head-font, size: 9.5pt, fill: rgb(255, 255, 255, 210), tracking: 0.18em)[
        __SERIES__]
      #v(0.9em)
      #text(font: head-font, size: 32pt, weight: "bold", fill: white)[__VOLUME__]
      #v(0.5em)
      #text(font: head-font, size: 13pt, fill: rgb(255, 255, 255, 225))[__SUBTITLE__]
      #v(1.1em)
      #line(length: 6.2cm, stroke: 1.2pt + white)
      #v(0.9em)
      #text(font: head-font, size: 10.5pt, fill: rgb(255, 255, 255, 205))[__AUTHOR__　·　__YEAR__]
    ],
  )
]
"""

TITLEPAGE = r"""
#page(margin: (x: 2.35cm, top: 5.6cm, bottom: 2.3cm), numbering: none, header: none, footer: none)[
  #set par(first-line-indent: 0em)
  #align(center)[
    #text(font: head-font, size: 10pt, fill: luma(120), tracking: 0.2em)[__SERIES__]
    #v(2.2em)
    #text(font: head-font, size: 30pt, weight: "bold")[__VOLUME__]
    #v(1.0em)
    #text(font: head-font, size: 13pt, fill: luma(90))[__SUBTITLE__]
    #v(3.0em)
    #line(length: 7cm, stroke: 1.1pt + accent)
    #v(3.4em)
    #text(font: head-font, size: 12pt)[__AUTHOR__]
    #v(1.0em)
    #text(font: head-font, size: 10.5pt, fill: luma(110))[__YEAR__]
  ]
]
"""

COLOPHON = r"""
#page(margin: (x: 2.35cm, top: 14.5cm, bottom: 2.3cm), numbering: none, header: none, footer: none)[
  #set par(first-line-indent: 0em, justify: false)
  #text(size: 8.8pt, fill: luma(105))[
    __VOLUME__　（__SERIES__ · 第 __NO__ 册）\
    作者：Dr. Dezeming\
    版本：2026 年 11 月\
    \
    本书文字与插图采用 CC BY-NC-SA 4.0 许可发布，转载请注明作者与出处。\
    书中涉及的论文、数据集与模型归各自作者所有。\
    \
    排版：typst　·　插图：matplotlib 程序绘制
  ]
]
"""


def build_preamble(meta: dict, structure: dict, tmp: Path) -> str:
    title = f"{meta['series']} · {meta['title']}"
    running = f"{meta['series']}　·　{meta['title']}"
    kv = {
        "__TITLE__": json.dumps(title, ensure_ascii=False),
        "__AUTHOR__": json.dumps(meta["author"], ensure_ascii=False),
        "__KEYWORDS__": ", ".join(
            json.dumps(k, ensure_ascii=False)
            for k in meta.get("keywords", ["test-time training"])
        ),
        "__ACCENT__": meta["accent"],
        "__ACCENT_SOFT__": meta["accent_soft"],
        "__RUNNING__": running,
    }
    text = PREAMBLE
    for k, v in kv.items():
        text = text.replace(k, v)

    cover_cfg = structure.get("cover", {})
    cover = COVER
    cover = cover.replace("__COVER_IMG__", cover_cfg.get("image", "cover.jpg"))
    cover = cover.replace("__SERIES__", meta["series"])
    cover = cover.replace("__VOLUME__", meta["title"])
    cover = cover.replace("__SUBTITLE__", meta["subtitle"])
    cover = cover.replace("__AUTHOR__", meta["author"])
    cover = cover.replace("__YEAR__", meta["year"])
    text = text.replace("__COVER__", cover)

    tp = TITLEPAGE
    for k, v in {
        "__SERIES__": meta["series"],
        "__VOLUME__": meta["title"],
        "__SUBTITLE__": meta["subtitle"],
        "__AUTHOR__": meta["author"],
        "__YEAR__": meta["year"],
    }.items():
        tp = tp.replace(k, v)

    cp = COLOPHON
    for k, v in {
        "__SERIES__": meta["series"],
        "__VOLUME__": meta["title"],
        "__NO__": meta.get("no", "01"),
    }.items():
        cp = cp.replace(k, v)

    return text + "\n" + tp + "\n" + cp + "\n#pagebreak(weak: true)\n"


def build_book(book: str, keep: bool = False) -> Path:
    book_dir = (ROOT / book).resolve()
    if not book_dir.exists():
        raise SystemExit(f"找不到分册目录：{book_dir}")
    meta, sections = collect_meta(book_dir)

    tmp = TMP_ROOT / meta["id"]
    if tmp.exists():
        shutil.rmtree(tmp)
    tmp.mkdir(parents=True, exist_ok=True)

    src_images = book_dir / "images"
    if src_images.exists():
        shutil.copytree(src_images, tmp / "images")

    common = book_dir.parent / "common"
    for name in ("cover-beginner.jpg", "cover-mastery.jpg", "back.jpg"):
        if (common / name).exists():
            shutil.copy(common / name, tmp / name)

    structure = json.loads((book_dir / "structure.json").read_text(encoding="utf-8"))

    parts: list[str] = [build_preamble(meta, structure, tmp)]

    # 目录：两级
    parts.append(
        '#heading(numbering: none, outlined: false, bookmarked: false)'
        '[#text(font: head-font, size: 19pt, weight: "bold")[目　录]]\n'
        "#v(0.6em)\n"
        "#line(length: 100%, stroke: 1.6pt + accent)\n"
        "#v(1.1em)\n"
        "#outline(title: none, depth: 2, indent: auto)\n"
        "#pagebreak(weak: true)\n"
    )

    for idx, item in enumerate(sections):
        path = book_dir / item["file"]
        if not path.exists():
            raise SystemExit(f"缺少章节文件：{path}")
        body = md_to_typst(path.read_text(encoding="utf-8"), path)
        if idx == 0:
            body = "#pagebreak(weak: false)\n" + body
        parts.append(body)

    doc = "\n".join(parts)
    doc_typ = tmp / "doc.typ"
    doc_typ.write_text(doc, encoding="utf-8", newline=chr(10))

    out_pdf = tmp / meta["pdf"]
    try:
        import typst

        typst.compile(str(doc_typ), output=str(out_pdf), root=str(tmp))
    except Exception as exc:  # noqa: BLE001
        log(f"[失败] typst 编译出错：{exc}")
        log(f"中间文件保留在：{tmp}")
        raise

    target = ROOT / "output" / meta["pdf"]
    target.parent.mkdir(exist_ok=True)
    shutil.copy(out_pdf, target)

    pages = 0
    try:
        import pymupdf

        with pymupdf.open(target) as doc_pdf:
            pages = doc_pdf.page_count
    except Exception:  # noqa: BLE001
        pass

    size_mb = target.stat().st_size / 1024 / 1024
    log(f"[完成] {target}  共 {pages} 页，{size_mb:.1f} MB")
    if not keep:
        pass
    return target


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--book", required=True, help="如 books/beginner")
    ap.add_argument("--keep", action="store_true", help="保留中间文件")
    args = ap.parse_args()
    book = args.book.replace("\\", "/").rstrip("/")
    build_book(book, keep=args.keep)


if __name__ == "__main__":
    main()
