#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""构建前体检：结构、链接、图片、页数、体积。

    python books/build/check.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOOKS = ["beginner", "mastery"]

errors: list[str] = []
warns: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warns.append(msg)


def strip_code(text: str) -> str:
    """去掉围栏代码块与行内代码，避免误判里面的链接与引号。"""
    out = []
    in_fence = False
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        out.append(re.sub(r"`[^`]*`", "", line))
    return "\n".join(out)


def check_fences(text: str, where: str) -> None:
    depth = 0
    for i, line in enumerate(text.split("\n"), 1):
        if line.strip().startswith("```"):
            depth = 1 - depth
    if depth != 0:
        err(f"{where}: 代码围栏没有成对闭合")


def check_heading(line: str, where: str, lineno: int) -> None:
    body = line.lstrip("#").strip()
    bad = [c for c in "#*_[]\\`$<>" if c in body]
    if bad and not line.lstrip().startswith("```"):
        warn(f"{where}:{lineno} 标题里含特殊字符 {''.join(bad)}：{body}")


def resolve(base_dir: Path, target: str) -> bool:
    target = target.split("#")[0].split("?")[0]
    if not target or target.startswith(":"):
        return True
    if target.startswith(("http://", "https://", "mailto:")):
        return True
    if target.startswith("/"):
        p = (ROOT / target.lstrip("/")).resolve()
    else:
        p = (base_dir / target).resolve()
    return p.exists()


def check_markdown(path: Path) -> None:
    rel = path.relative_to(ROOT).as_posix()
    text = path.read_text(encoding="utf-8")
    check_fences(text, rel)

    raw_lines = text.split("\n")
    in_fence = False
    for i, line in enumerate(raw_lines, 1):
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if s.startswith("#"):
            check_heading(s, rel, i)

    clean = strip_code(text)
    for m in re.finditer(r"!\[[^\]]*\]\(([^)\s]+)", clean):
        src = m.group(1)
        if not resolve(path.parent, src):
            err(f"{rel}: 图片不存在 -> {src}")
    for m in re.finditer(r"<img[^>]+src=\"([^\"]+)\"", clean):
        src = m.group(1)
        if not resolve(path.parent, src):
            err(f"{rel}: 图片不存在 -> {src}")
    for m in re.finditer(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)", clean):
        dst = m.group(1)
        if dst.startswith("http"):
            continue
        if not resolve(path.parent, dst):
            err(f"{rel}: 链接失效 -> {dst}")


def pdf_pages(pdf: Path) -> int:
    try:
        import pymupdf

        with pymupdf.open(pdf) as doc:
            return doc.page_count
    except Exception as exc:  # noqa: BLE001
        warn(f"无法读取 PDF 页数 {pdf.name}: {exc}")
        return -1


def check_book(book: str) -> tuple[str, int]:
    bdir = ROOT / "books" / book
    files = ["README.md", "_sidebar.md", "book.json", "structure.json"]
    for f in files:
        if not (bdir / f).exists():
            err(f"books/{book} 缺少 {f}")
    if not (bdir / "book.json").exists() or not (bdir / "structure.json").exists():
        return "", -1

    meta = json.loads((bdir / "book.json").read_text(encoding="utf-8"))
    sections = json.loads((bdir / "structure.json").read_text(encoding="utf-8"))["sections"]

    for item in sections:
        p = bdir / item["file"]
        if not p.exists():
            err(f"books/{book} 缺少章节文件 {item['file']}")
        else:
            check_markdown(p)

    for extra in ["README.md", "_sidebar.md", "front/preface.md"]:
        p = bdir / extra
        if p.exists():
            check_markdown(p)

    # 侧栏里的绝对路径
    sb = bdir / "_sidebar.md"
    if sb.exists():
        for m in re.finditer(r"\]\((/[^)\s']+)", strip_code(sb.read_text(encoding="utf-8"))):
            target = m.group(1).lstrip("/")
            if not (ROOT / target).exists():
                err(f"books/{book}/_sidebar.md: 侧栏路径不存在 -> {m.group(1)}")

    pdf = ROOT / "output" / meta["pdf"]
    pages = -1
    if pdf.exists():
        pages = pdf_pages(pdf)
        size_mb = pdf.stat().st_size / 1024 / 1024
        if size_mb > 20:
            err(f"{pdf.name} 体积 {size_mb:.1f} MB 超过 20 MB")
    else:
        warn(f"{pdf.name} 尚未生成")
    return meta["pdf"], pages


def check_root() -> None:
    idx = list(ROOT.glob("index.html"))
    if len(idx) != 1:
        err(f"根目录 index.html 数量为 {len(idx)}")
    for f in ("README.md", "_sidebar.md", "_coverpage.md", ".nojekyll"):
        if not (ROOT / f).exists():
            err(f"根目录缺少 {f}")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for m in re.finditer(r"\]\(([^)\s]+)\)", strip_code(readme)):
        dst = m.group(1)
        if dst.startswith("http"):
            continue
        if not resolve(ROOT, dst):
            err(f"README.md: 链接失效 -> {dst}")


def main() -> None:
    check_root()
    names: dict[str, str] = {}
    pages: dict[str, int] = {}
    for book in BOOKS:
        if not (ROOT / "books" / book).exists():
            err(f"缺少分册目录 books/{book}")
            continue
        pdf, page_count = check_book(book)
        if pdf:
            if pdf in names:
                err(f"PDF 文件名重复：{pdf}（{names[pdf]} 与 {book}）")
            names[pdf] = book
            pages[book] = page_count

    # README 表格里的页数
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for book, page_count in pages.items():
        if page_count < 0:
            continue
        row = re.search(r"\|\s*0?\d\s*\|\s*\[[^\]]+\]\(books/" + book + r"/README\.md\)[^|]*\|[^|]*\|\s*(\d+)\s*\|", readme)
        if not row:
            warn(f"README 表格里找不到 {book} 的页数行")
        elif int(row.group(1)) != page_count:
            err(f"README 表格页数 {row.group(1)} 与实际 {page_count} 不符（{book}）")

    for w in warns:
        print(f"[warn] {w}")
    if errors:
        for e in errors:
            print(f"[fail] {e}")
        print(f"\n体检未通过：{len(errors)} 个问题")
        sys.exit(1)
    print(f"体检通过：{len(BOOKS)} 册，{sum(1 for p in pages.values() if p > 0)} 个 PDF")


if __name__ == "__main__":
    main()
