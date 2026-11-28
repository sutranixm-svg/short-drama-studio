---
name: drama-edit-music
description: "主 Bot（yuanyi-drama-director）后期剪辑、混音、配乐与字幕合成技能参考。读取 prompts/00_master_edit.md（E01—E10）并调用 tools/render_cut.py 完成成片合成与六项交付自查。"
---

# 后期剪辑、配乐与成片合成（归属主 Bot `yuanyi-drama-director`）

在新版「1 主 4 子」架构中，后期剪辑与声音合成由**主 Bot（`yuanyi-drama-director`）**亲自执掌，对应专属提示词库 **`prompts/00_master_edit.md`**（`P41—P50` / `E01—E10`）。

## 强制合成与验收流程

1. **核收上游单镜素材**：确认 Bot 4 已交付 9 段通过质检的 `1—3s` 无 BGM 视频（`shot_01.mp4`—`shot_09.mp4`），复算总时长为 15 秒（单集 4 组共 60 秒）。
2. **声音分层规划（`E01—E07`）**：
   - 连续独白/自述旁白采用同一 `TAKE` 独立音轨跨镜铺设，不逐镜重读；
   - 环境底声跨镜延续不重启，动作拟音对齐触碰瞬间；
   - 原创纯音乐（无人声/哼唱）围绕整集情绪曲线铺设，人声对白区间自动压低 BGM（Ducking）。
3. **调用 FFmpeg 自动粗剪合成**：
   ```bash
   python tools/render_cut.py \
     --clips workspace/<剧名>/<段落>/clips/shot_01.mp4 ... shot_09.mp4 \
     --voice workspace/<剧名>/<段落>/audio/monologue.mp3 \
     --bgm workspace/<剧名>/audio/bgm.mp3 \
     --srt workspace/<剧名>/<段落>/subs.srt \
     --out workspace/<剧名>/<段落>/final_cut.mp4
   ```
4. **成片落盘核验与六项自查（`E08—E10`）**：确认 `final_cut.mp4` 真实落盘且时长、音轨、字幕避让达标，区分保留「无 BGM 基础版」与「配乐展示版」，严禁将未执行合成的结果报为已成片。
