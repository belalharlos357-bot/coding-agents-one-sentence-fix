#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents — writes the prompt line to entry.txt."""

import os
import sys

SENTENCE = (
    "Never say a fix works until you have rerun the failing test and pasted "
    "its output; if you cannot run it, state exactly what remains unverified."
)


def validate(text: str) -> None:
    """自检：非空白、无首尾空白、单行、单句、长度 1-200、UTF-8 可编码。"""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if text != text.strip():
        raise ValueError("entry text must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry text length {len(text)} outside 1-200")
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or not text.endswith((".", "!", "?")):
        raise ValueError("entry text must be exactly one sentence")
    text.encode("utf-8")


def output_target() -> str:
    """评分口径只写输出目录：MAKEFUN_OUTPUT_DIR 优先，其次 /output。

    评分时仓库挂在只读 /bot，绝不能往脚本目录写文件；
    仅当输出目录不存在（本地开发）时才回退脚本目录。
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir):
        return os.path.join(out_dir, "entry.txt")
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> int:
    validate(SENTENCE)
    target = output_target()
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(target, 0o644)
    with open(target, "r", encoding="utf-8", newline="") as f:
        if f.read() != SENTENCE:
            raise ValueError("read-back mismatch after writing entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
