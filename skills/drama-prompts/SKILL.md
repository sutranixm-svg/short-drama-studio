---
name: drama-prompts
description: "Bot 4（sub-animation）15秒九镜无BGM单镜动画生成技能。结合 Bot 1 九镜分镜词与 Bot 3 切分的九宫格单帧，读取 character_lock.md 逐镜调用 tools/gen_video.py 生成 9 段 1—3s 无 BGM 视频并执行 shared_qa.md 验收。专属挂载 prompts/04_bot4_animation.md。"
---

# Bot 4：15 秒九镜无 BGM 动画生成（sub-animation）

接收主 Bot（`yuanyi-drama-director`）派单，仅挂载并读取专属提示词库 **`prompts/04_bot4_animation.md`**（含 `P04—P07`、`Q08`、`X04` 共 6 条）及共用质检 **`prompts/shared_qa.md`**（`P10`）。

## 强制执行流水线

1. **读取三方输入**：
   - `workspace/<剧名>/assets/character_lock.md`（提取 `FIXED_ANCHOR`）；
   - Bot 1 输出的 15 秒九镜分镜表（核实每镜 `1—3s` 且 9 镜相加 = `15s`，明确四类声音标定）；
   - Bot 3 切分落盘的 9 张独立单镜首帧 `workspace/<剧名>/<段落>/frames/shot_01.png`—`shot_09.png`（严禁直接把整张 `3×3` 九宫格拼图原图塞入单镜 `--first-frame`）。
2. **逐镜生成 1—3 秒无 BGM 视频**：
   逐镜拼接 `FIXED_ANCHOR` 与运动/口型/闭嘴指令，调用终端脚本生成真实 `.mp4` 文件：
   ```bash
   python tools/gen_video.py \
     --lock-file workspace/<剧名>/assets/character_lock.md \
     --first-frame workspace/<剧名>/<段落>/frames/shot_01.png \
     --duration 2.0 \
     --prompt "<FIXED_ANCHOR + 单一主要动作与运镜 + 口型/闭嘴规则 + 无背景音乐无字幕水印>" \
     --out workspace/<剧名>/<段落>/clips/shot_01.mp4
   ```
3. **严守真视频生成与声音红线**：
   - **绝对禁止静态图拉长/缩放平移冒充视频**：必须使用真实 AI 图生视频模型（即梦 / 可灵 / 百炼 / 本地 ComfyUI MiniMax H3 等）按分镜提示词生成真实帧间动态；若视频模型不可用必须如实阻断报错，严禁用 FFmpeg `-loop 1` / `zoompan` 静态图拉长或 `mock` 占位片冒充正式视频；
   - **严禁生成背景音乐（BGM）**、歌词哼唱或画面硬字幕；
   - **内心独白与角色自述旁白镜头人物嘴唇必须轻闭静止**；现场可见对白仅当前说话者同步口型，现场画外音镜头听者不代动嘴。
4. **落盘与 P10 质检门禁**：核实 9 个 `.mp4` 全部真实落盘（大小 > 0 字节）、总时长复算为 15 秒，并按 `prompts/shared_qa.md (P10)` 逐镜判定为「可留用」后，移交主 Bot 调用 `tools/render_cut.py` 后期合成。
