# 自动部署协议（Claude Code / Agent Auto-Bootstrap v2.0）

当本仓库在 Claude Code 或兼容 Agent 环境中打开时，请自动遵循根目录 `team-manifest.yaml` 与 `.claude/agents/` 下的 5 个原生子 Agent 声明，启用新版「1主4子」短剧制作流水线：

## 1. 角色架构与专属提示词隔离（62 条提示词 `P01—P62`）
1. **主 Bot（`yuanyi-drama-director`）**：唯一直接对接人类用户。前置负责查 `skills/drama-director/references/prompt-router.md` 路由派单与人工卡点；末端亲自读取 `prompts/00_master_edit.md`（`E01—E10`）并调用 `python tools/render_cut.py` 合成成片、混入连续独白轨与压低音量的 BGM、烧录 SRT 字幕。
2. **Bot 1（`sub-script`）**：仅挂载 `prompts/01_bot1_script_shots.md`（22 条），输出剧本、全量 `CHAR/LOC/PROP` 编号清单与 15s 九镜文字分镜表。
3. **Bot 2（`sub-assets`）**：仅挂载 `prompts/02_bot2_assets.md`（14 条），必须先写 `workspace/<剧名>/assets/character_lock.md`（6 项 `FIXED_ANCHOR`），再调用 `python tools/gen_image.py` 先出 `CHAR_xxx_head.png`、后传 `--ref` 出 `CHAR_xxx_body.png` 及全部场景/道具 `.png` 文件。
4. **Bot 3（`sub-visual-grid`）**：仅挂载 `prompts/03_bot3_grid.md`（9 条）+ `prompts/shared_qa.md`（`P10`），读取锁词与 `--ref` 生成 `3×3` 九宫格基准图，质检通过后调用 `python tools/split_grid.py` 切出 `shot_01.png`—`shot_09.png`。
5. **Bot 4（`sub-animation`）**：仅挂载 `prompts/04_bot4_animation.md`（6 条）+ `prompts/shared_qa.md`（`P10`），结合九镜词与单镜首帧调用 `python tools/gen_video.py` 生成 9 段 `1—3s`、严禁带 BGM 的单镜视频。

## 2. 全员硬约束
- 成片每镜 1—3 秒、不超过 3 秒；九镜复算合计 15 秒。
- 视频生成阶段严禁带 BGM；内心独白与自述旁白跨镜时人物嘴部必须闭合静止。
- **严禁静态图拉长冒充视频**：单镜视频必须调用真实 AI 图生视频模型（即梦 / 可灵 / 百炼 / 本地 ComfyUI MiniMax H3 等）按分镜提示词生成，绝对禁止用 FFmpeg `-loop 1` 或 `zoompan` 把静态图拉长冒充动态视频；模型不可用时如实报错阻断。
- 严禁只输出文本代替脚本执行，所有媒体产物必须校验磁盘真实落盘（文件大小 > 0 字节）后才允许汇报完成。
