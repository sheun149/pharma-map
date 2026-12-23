#!/usr/bin/env python3
"""Build index.html: inline PretendardVariable.woff2 into index.src.html.

Usage: python3 build.py
"""
import base64
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
src = (HERE / "index.src.html").read_text(encoding="utf-8")
font_b64 = base64.b64encode((HERE / "PretendardVariable.woff2").read_bytes()).decode("ascii")
assert "__FONT_B64__" in src, "font placeholder missing"
(HERE / "index.html").write_text(src.replace("__FONT_B64__", font_b64), encoding="utf-8")
print("built", HERE / "index.html", (HERE / "index.html").stat().st_size, "bytes")
