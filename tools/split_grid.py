#!/usr/bin/env python3
"""将 Bot 3 生成的 3x3 九宫格基准图自动裁切为 9 张独立单镜首帧（shot_01.png ~ shot_09.png）。

解决流水线断点：防止下游 Bot 4 直接把整张 3x3 九宫格拼图原图传给 gen_video.py 导致“九格同时平移”。
底层直接复用 FFmpeg / ffprobe，零额外第三方图像库依赖。
"""
import argparse
import json
import os
import subprocess


def _run(cmd: list, label: str = "FFmpeg") -> str:
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"{label} 执行失败:\n{res.stderr}")
    return res.stdout.strip()


def _probe_size(image_path: str) -> tuple[int, int]:
    out = _run(
        [
            "ffprobe", "-v", "error",
            "-select_streams", "v:0",
            "-show_entries", "stream=width,height",
            "-of", "csv=p=0",
            image_path,
        ],
        "ffprobe",
    )
    w_str, h_str = out.splitlines()[0].split(",")[:2]
    return int(w_str), int(h_str)


def split_grid(grid_path: str, out_dir: str, prefix: str = "shot", gutter: int = 0) -> dict:
    if not os.path.isfile(grid_path) or os.path.getsize(grid_path) == 0:
        raise FileNotFoundError(f"九宫格文件不存在或为空: {grid_path}")

    os.makedirs(out_dir, exist_ok=True)
    width, height = _probe_size(grid_path)
    cell_w = width // 3
    cell_h = height // 3
    if cell_w <= 2 * gutter or cell_h <= 2 * gutter:
        raise ValueError(f"九宫格尺寸过小 ({width}x{height}) 或 gutter ({gutter}) 过大")

    frames = []
    idx = 1
    for row in range(3):
        for col in range(3):
            x = col * cell_w + gutter
            y = row * cell_h + gutter
            w = cell_w - 2 * gutter
            h = cell_h - 2 * gutter
            out_file = os.path.join(out_dir, f"{prefix}_{idx:02d}.png")
            _run([
                "ffmpeg", "-y", "-i", grid_path,
                "-vf", f"crop={w}:{h}:{x}:{y}",
                "-frames:v", "1",
                out_file,
            ])
            if not os.path.isfile(out_file) or os.path.getsize(out_file) == 0:
                raise RuntimeError(f"第 {idx} 格裁切未落盘: {out_file}")
            frames.append({
                "shot": idx,
                "output": out_file.replace("\\", "/"),
                "size": f"{w}x{h}",
                "file_size": os.path.getsize(out_file),
            })
            idx += 1

    return {
        "status": "ok",
        "grid": grid_path,
        "grid_size": f"{width}x{height}",
        "count": len(frames),
        "verified": True,
        "frames": frames,
    }


def main():
    parser = argparse.ArgumentParser(description="短剧 - 3x3 九宫格自动切分为 9 张独立单镜首帧")
    parser.add_argument("--grid", required=True, help="输入的 3x3 九宫格图片路径")
    parser.add_argument("--out-dir", required=True, help="切分后的 9 张首帧输出目录，如 workspace/demo/ep01/frames")
    parser.add_argument("--prefix", default="shot", help="输出文件名前缀，默认 shot（生成 shot_01.png ~ shot_09.png）")
    parser.add_argument("--gutter", type=int, default=0, help="可选：每格四周向内裁除的分格线像素宽度，默认 0")
    args = parser.parse_args()

    res = split_grid(args.grid, args.out_dir, prefix=args.prefix, gutter=args.gutter)
    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
