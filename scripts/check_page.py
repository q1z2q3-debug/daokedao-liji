#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""单课页字节预估：按 build_site.py 的同一管线（pandoc）把一篇 md 渲成正文，去标签计 UTF-8 字节。

用法：python3 scripts/check_page.py book/LJ1854-*.md
判据：≥6000 B 为读本课页闸门（本轮目标 ≥6800 B，留余量）。
只估不写 docs/，可并发跑。
"""
import importlib.util
import os
import re
import sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("build_site", os.path.join(_here, "build_site.py"))
_bs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_bs)


def conv(md_text: str) -> str:
    return _bs.conv(md_text)


def main():
    for p in sys.argv[1:]:
        t = open(p, encoding="utf-8").read()
        h = conv(t)
        x = re.sub(r"<[^>]+>", "", h)
        n = len(re.sub(r"\s+", "", x).encode())
        print(f"{p}\t{n}\t{'OK' if n >= 6000 else 'SHORT'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
