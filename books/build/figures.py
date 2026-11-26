#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""按顺序执行各章插图脚本。

    python books/build/figures.py           全部重画
    python books/build/figures.py ch03      只画第 3 章（两册同名章都画）
"""

from __future__ import annotations

import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CODE = ROOT / "books" / "code"


def main() -> None:
    only = sys.argv[1] if len(sys.argv) > 1 else None
    scripts = sorted(CODE.glob("*/ch*.py"))
    if only:
        scripts = [s for s in scripts if s.stem == only]
        if not scripts:
            raise SystemExit(f"找不到插图脚本：{only}")
    for script in scripts:
        print(f"[{script.parent.name}/{script.name}]")
        runpy.run_path(str(script), run_name="__main__")


if __name__ == "__main__":
    main()
