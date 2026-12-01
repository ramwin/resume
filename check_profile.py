#!/usr/bin/env python3
"""检查 linkedin.md / maimai.md 里各字段是否超出平台字数上限。

约定: 每个字段写在
    <!-- field: 名字 | limit: 220 -->
    ...正文...
    <!-- /field -->
之间。正文按原样计数(含空格与换行), 因为平台就是这么算的。

没有找到任何字段的文档视为错误(防止文件改名/标记写错后检查被静默跳过)。
"""

import argparse
import re
import sys

FIELD_RE = re.compile(r"<!--\s*field:\s*([A-Za-z0-9_.-]+)\s*\|\s*limit:\s*(\d+)\s*-->")
END_RE = re.compile(r"<!--\s*/field\s*-->")

DEFAULT_FILES = ["linkedin.md", "maimai.md"]


def parse(text):
    fields = []
    pos = 0
    while True:
        m = FIELD_RE.search(text, pos)
        if not m:
            break
        end = END_RE.search(text, m.end())
        if not end:
            raise SystemExit(f"字段 {m.group(1)} 没有配对的 <!-- /field -->")
        body = text[m.end():end.start()].strip("\n")
        while "\n\n\n" in body:
            body = body.replace("\n\n\n", "\n\n")
        fields.append((m.group(1), int(m.group(2)), body))
        pos = end.end()
    return fields


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*", default=DEFAULT_FILES)
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    failed = False
    total = 0
    for path in args.files or DEFAULT_FILES:
        try:
            with open(path, encoding="utf-8") as f:
                text = f.read()
        except FileNotFoundError:
            print(f"[FAIL] {path}: 文件不存在", file=sys.stderr)
            failed = True
            continue

        fields = parse(text)
        if not fields:
            print(f"[FAIL] {path}: 一个 <!-- field: --> 标记都没找到, 检查被跳过等于没检查",
                  file=sys.stderr)
            failed = True
            continue

        rows = []
        for name, limit, body in fields:
            n = len(body)
            total += 1
            over = n > limit
            failed = failed or over
            pct = n / limit * 100 if limit else 0
            rows.append((name, n, limit, pct, over))

        if not args.quiet:
            print(f"\n{path}")
            print(f"  {'字段':<22}{'字数':>6}{'上限':>7}{'占比':>8}  状态")
            for name, n, limit, pct, over in rows:
                status = "超限 ✗" if over else "ok"
                print(f"  {name:<22}{n:>6}{limit:>7}{pct:>7.0f}%  {status}")

    if not args.quiet:
        print(f"\n共检查 {total} 个字段: {'有超限 ✗' if failed else '全部在上限内 ✓'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
