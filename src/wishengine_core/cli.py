"""CLI for WishEngine Core (许愿机开源基元语言校验与 8 域免费种子实跑引擎)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .checker import check_intent_source, run_all_open_seeds


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="wish-core", description="WishEngine Open Primitive Checker & 8-Domain Seed Runner")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_chk = sub.add_parser("check")
    p_chk.add_argument("file")
    sub.add_parser("run-seeds")
    args = parser.parse_args(argv)

    if args.cmd == "check":
        res = check_intent_source(Path(args.file).read_text(encoding="utf-8"))
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0 if res["ok"] else 2

    if args.cmd == "run-seeds":
        res = run_all_open_seeds()
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0 if res["all_passed"] else 2

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
