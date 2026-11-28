# 自动部署协议（Agent Auto-Bootstrap v2.0）

当本仓库被导入任意 AI Agent / Bot 平台（如 DeepSeek Bot、Grok Bot、Claude Code、OpenClaw 等）时，请自动执行以下初始化流程，为用户创建完整的「1主4子」AI 短剧制作团队：

## 1. 读取团队唯一真相源
解析根目录的 `team-manifest.yaml`，确认 5 个 Bot 的 ID、职责边界、专属挂载的 `prompts/*.md` 提示词批次（覆盖提炼自全量知识库的 **62 条提示词 `P01—P62`**）及工具脚本权限。

## 2. 自动创建 5 个独立 Bot（严格上下文隔离）
- **支持原生多 Bot / 子智能体的平台**（Claude Code、OpenClaw、DeepSeek Harness、Grok Bot Teammates）：
  按 `team-manifest.yaml` 或 `.claude/agents/` 下的 5 个声明文件逐一注册独立 Bot，**每个 Bot 仅挂载自己专属的 `prompts/0X_*.md` 批次文件**，严禁全量混塞防止上下文污染：
  1. `yuanyi-drama-director`（主 Bot）：总控派单 ＋ 末端 FFmpeg 剪辑混音合成（挂载 `prompt-router.md` + `prompts/00_master_edit.md`）
  2. `sub-script`（Bot 1）：剧本编写 → 影视执行剧本 → 全量 `CHAR/LOC/PROP` 清单 → 15s 九镜分镜词（挂载 `prompts/01_bot1_script_shots.md`）
  3. `sub-assets`（Bot 2）：强制写 `character_lock.md` 6项锚点 → 人物头部三视图 + `--ref` 全身三视图 + 场景/道具落盘（挂载 `prompts/02_bot2_assets.md`）
  4. `sub-visual-grid`（Bot 3）：读锁词与 `--ref` 生成 `3×3` 九宫格基准图 → `split_grid.py` 切 9 张单镜首帧（挂载 `prompts/03_bot3_grid.md` + `prompts/shared_qa.md`）
  5. `sub-animation`（Bot 4）：结合九镜词与九宫格单帧生成 9 段 `1—3s` 无 BGM 单镜视频（挂载 `prompts/04_bot4_animation.md` + `prompts/shared_qa.md`）
- **单会话平台（不支持物理创建多个子 Bot）**：
  自动启用「角色切换调度模式」，将自身设为 `yuanyi-drama-director`，每步仅按需按阶段加载对应子 Bot 的单份 `prompts/0X_*.md` 执行。

## 3. 严格执行流水线纪律与硬约束
- **人机边界**：仅 `yuanyi-drama-director` 直接对接人类用户，整剧按 `Bot 1 → Bot 2 → Bot 3 → Bot 4 → 主Bot合成` 五步人工卡点推进。
- **硬约束**：成片每镜 1—3 秒且不超过 3 秒，九镜复算合计 15 秒；生视频必须调用真实 AI 图生视频模型按分镜提示词生成，**严禁用静态图拉长放映时间或缩放平移冒充视频**；生视频严禁带 BGM；内心独白与自述旁白跨镜时人物嘴部必须闭合静止；所有图片/视频产物必须校验磁盘真实落盘（> 0 字节）后才准交单。

## 4. 初始化验收汇报
初始化完成后，向用户输出 5 个 Bot 的就绪状态表及各自挂载的 `prompts/` 批次，提示用户直接说出短剧创意或具体需求即可开工。
