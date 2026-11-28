#!/usr/bin/env python3
"""
短剧 MCP Server（供支持 MCP 的 DeepSeek Bot / Grok Bot / Claude Code 直接调用）
启动方式：python tools/mcp_server.py
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fastmcp import FastMCP
from providers import generate_image, generate_video
from split_grid import split_grid

mcp = FastMCP("short-drama-tools")


@mcp.tool()
def tool_generate_image(prompt: str, output_path: str, ratio: str = "9:16", ref_image: str = None, provider: str = None) -> dict:
    """生成角色头部/全身三视图、场景空间基准图、道具图或九宫格基准图。支持本地文件作 ref_image。"""
    return generate_image(prompt, output_path, ratio=ratio, ref_image=ref_image, provider=provider)


@mcp.tool()
def tool_split_grid(grid_path: str, out_dir: str, prefix: str = "shot", gutter: int = 0) -> dict:
    """将 Bot 3 生成的 3x3 九宫格基准图裁切为 shot_01.png ~ shot_09.png 九张独立单镜首帧。"""
    return split_grid(grid_path, out_dir, prefix=prefix, gutter=gutter)


@mcp.tool()
def tool_generate_video(prompt: str, output_path: str, first_frame: str = None, duration: float = 2.0, provider: str = None) -> dict:
    """生成 1-3 秒单镜无 BGM 视频。支持本地首帧图片 first_frame。"""
    return generate_video(prompt, output_path, first_frame=first_frame, duration=duration, provider=provider)


@mcp.tool()
def tool_render_cut(clips: list[str], output_path: str, voice: str = None, bgm: str = None, srt: str = None) -> dict:
    """主 Bot 专用：使用 FFmpeg 将 9 个单镜视频按顺序拼接，叠加连续独白轨、压低音量的 BGM 与 SRT 字幕。"""
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    script = os.path.join(repo_root, "tools", "render_cut.py")
    cmd = [sys.executable, script, "--clips", *clips, "--out", output_path]
    if voice:
        cmd.extend(["--voice", voice])
    if bgm:
        cmd.extend(["--bgm", bgm])
    if srt:
        cmd.extend(["--srt", srt])
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        return {"status": "error", "stderr": res.stderr}
    return {"status": "ok", "output": output_path, "stdout": res.stdout}


if __name__ == "__main__":
    mcp.run()
