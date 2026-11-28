#!/usr/bin/env python3
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from providers import generate_image


def main():
    parser = argparse.ArgumentParser(description="短剧 - 统一生图工具（支持即梦/可灵/百炼/本地/mock）")
    parser.add_argument("--prompt", required=True, help="图片生成提示词（人物类须拼接 character_lock.md 的 FIXED_ANCHOR）")
    parser.add_argument("--out", required=True, help="输出图片路径，如 workspace/demo/assets/CHAR_001_head.png")
    parser.add_argument("--ratio", default="9:16", help="画幅比例，默认 9:16（三视图可用 16:9）")
    parser.add_argument("--ref", default=None, help="参考图本地路径或URL（如生成全身三视图时传入 CHAR_001_head.png）")
    parser.add_argument("--lock-file", default=None, help="可选：校验指定的 character_lock.md 锁词文件已存在且非空")
    parser.add_argument("--provider", default=None, help="覆盖 .env 中的 IMAGE_PROVIDER（mock/jimeng/kling/bailian/local）")
    args = parser.parse_args()

    if args.lock_file:
        if not os.path.isfile(args.lock_file) or os.path.getsize(args.lock_file) == 0:
            raise SystemExit(f"人物锁词文件不存在或为空，请先写入 6 项 FIXED_ANCHOR: {args.lock_file}")

    res = generate_image(args.prompt, args.out, ratio=args.ratio, ref_image=args.ref, provider=args.provider)
    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
