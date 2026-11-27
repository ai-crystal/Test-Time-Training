#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""扩写后的正文体检：字数、标题、围栏、数学命令、引号、跨册词、图号。

    python books/build/lint.py           全部章节
    python books/build/lint.py beginner  只查一册
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOOKS = {"beginner": "books/beginner", "mastery": "books/mastery"}

BAD_MATH = [
    r"\begin", r"\end", r"\operatorname", r"\tag", r"\limits", r"\substack",
    r"\bm", r"\boldsymbol", r"\color", r"\mathds", r"\overline",
    r"\underline", r"\stackrel",
]
CROSS = ["入门篇", "精通篇", "这套书", "上一册", "下一册", "本书"]
TITLE_BAD = set("#*_[]\\`$<>")

problems: list[str] = []
notes: list[str] = []


def strip_code(text: str) -> str:
    out, fence = [], False
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        out.append(re.sub(r"`[^`]*`", "", line))
    return "\n".join(out)


def check_chapter(path: Path, min_chars: int) -> None:
    raw = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT).as_posix()
    chars = len(re.sub(r"\s", "", raw))
    if chars < min_chars:
        notes.append(f"{rel}: 正文 {chars} 字，低于目标 {min_chars}")

    lines = raw.split("\n")
    if not lines[0].startswith("# 第 "):
        problems.append(f"{rel}: 首行不是一级章节标题 -> {lines[0][:40]}")
    if "　" not in lines[0]:
        notes.append(f"{rel}: 章标题缺全角空格分隔")

    # 围栏配对
    fences = [i for i, l in enumerate(lines, 1) if l.strip().startswith("```")]
    if len(fences) % 2:
        problems.append(f"{rel}: 代码围栏数量为奇数（{len(fences)}）")

    body = strip_code(raw)

    # 标题特殊字符（跳过代码块内部）
    in_fence = False
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if s.startswith("#"):
            title = s.lstrip("#").strip()
            bad = sorted(set(title) & TITLE_BAD)
            if bad:
                problems.append(f"{rel}:{i}: 标题含特殊字符 {''.join(bad)}")

    # 禁用数学命令
    for cmd in BAD_MATH:
        if cmd in body:
            problems.append(f"{rel}: 使用了禁用命令 {cmd}")

    # 英文双引号（正文里）
    if '"' in body:
        cnt = body.count('"')
        problems.append(f"{rel}: 正文含 {cnt} 个英文双引号，应改为中文引号")

    # 跨册词
    for w in CROSS:
        if w in body:
            problems.append(f"{rel}: 出现跨册/自指词“{w}”")

    # 行内换行符
    if "\\\\" in body:
        problems.append(f"{rel}: 含 LaTeX 换行符 \\\\，typst 转换易出错")

    # 表格列数
    for i, line in enumerate(body.split("\n"), 1):
        s = line.strip()
        if s.startswith("|") and s.endswith("|") and s.count("|") > 5:
            notes.append(f"{rel}: 表格超过 4 列，行 {i}")

    # 图片引用与图号
    imgs = re.findall(r"!\[图 (\d+)-(\d+)　([^\]]*)\]\(\.\./images/(ch\d+)/([^)]+)\)", raw)
    seen = []
    for chap, no, cap, d, fn in imgs:
        if d != path.stem:
            problems.append(f"{rel}: 图片目录与章号不符 -> {d}/{fn}")
        if not (path.parent.parent / "images" / d / fn).exists():
            problems.append(f"{rel}: 图片文件不存在 -> {d}/{fn}")
        seen.append(int(no))
    if seen != sorted(seen):
        problems.append(f"{rel}: 图号未按顺序 {seen}")
    for m in re.finditer(r"图 (\d+)-(\d+)(?!　)", body):
        pass  # 正文引用不做强校验


def main() -> None:
    targets = [sys.argv[1]] if len(sys.argv) > 1 else list(BOOKS)
    for name in targets:
        base = ROOT / BOOKS[name]
        for p in sorted((base / "chapters").glob("ch*.md")):
            check_chapter(p, 12000 if name == "beginner" else 13000)

    for n in notes:
        print(f"[note] {n}")
    if problems:
        for p in problems:
            print(f"[fail] {p}")
        print(f"\n共 {len(problems)} 个问题")
        sys.exit(1)
    print(f"lint 通过（{len(notes)} 条提示）")


if __name__ == "__main__":
    main()
