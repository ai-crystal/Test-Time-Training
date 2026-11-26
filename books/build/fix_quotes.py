#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把正文里的英文直引号成对替换成中文引号，跳过代码块与行内代码。

    python books/build/fix_quotes.py books/beginner/chapters/ch01.md
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


def fix_text(text: str) -> str:
    out_lines = []
    in_fence = False
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        if in_fence:
            out_lines.append(line)
            continue
        # 拆出行内代码，只处理普通片段
        parts = re.split(r"(`[^`]*`)", line)
        for i, part in enumerate(parts):
            if part.startswith("`") and part.endswith("`") and len(part) > 1:
                continue
            buf = []
            open_q = True
            for ch in part:
                if ch == '"':
                    buf.append("“" if open_q else "”")
                    open_q = not open_q
                else:
                    buf.append(ch)
            parts[i] = "".join(buf)
        out_lines.append("".join(parts))
    return "\n".join(out_lines)


def main() -> None:
    for arg in sys.argv[1:]:
        p = Path(arg)
        src = p.read_text(encoding="utf-8")
        dst = fix_text(src)
        if dst != src:
            p.write_text(dst, encoding="utf-8")
            print(f"fixed: {p}")
        else:
            print(f"clean: {p}")


if __name__ == "__main__":
    main()
