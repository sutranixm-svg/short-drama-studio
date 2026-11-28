#!/usr/bin/env python3
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from providers import generate_video


def main():
    parser = argparse.ArgumentParser(description="短剧 - 统一图生视频工具（单镜 1-3 秒，无BGM）")
    parser.add_argument("--prompt", required=True, help="单镜运动与运镜提示词（须含 FIXED_ANCHOR 且禁 BGM）")
    parser.add_argument("--out", required=True, help="输出视频路径，如 workspace/demo/ep01/clips/shot_01.mp4")
    parser.add_argument("--first-frame", default=None, help="单镜首帧图片路径或URL（切分自九宫格的 shot_XX.png）")
    parser.add_argument("--duration", type=float, default=2.0, help="成片目标时长（硬约束 1.0-3.0 秒）")
    parser.add_argument("--lock-file", default=None, help="可选：校验指定的 character_lock.md 锁词文件已存在且非空")
    parser.add_argument("--provider", default=None, help="覆盖 .env 中的 VIDEO_PROVIDER（mock/jimeng/kling/bailian/local）")
    args = parser.parse_args()

    if args.lock_file:
        if not os.path.isfile(args.lock_file) or os.path.getsize(args.lock_file) == 0:
            raise SystemExit(f"人物锁词文件不存在或为空: {args.lock_file}")

    res = generate_video(args.prompt, args.out, first_frame=args.first_frame, duration=args.duration, provider=args.provider)
    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
