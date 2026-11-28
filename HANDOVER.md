# 项目交接文档：short-drama-studio（元一 AI 短剧多智能体团队）

**交接用途**：将本文件放入本地仓库根目录，或直接发送给新的 AI 编程助手（Cursor / Claude Code / Gemini CLI / Windsurf / DeepSeek Bot 等），即可在不丢失上下文的情况下无缝继续开发与修复。

## 一、 项目基本信息
- **GitHub 仓库**：`https://github.com/sutranixm-svg/short-drama-studio`
- **项目目标**：打造一个开源、可一键导入主流 AI Bot 平台（DeepSeek Bot / Grok Bot / Claude Code / OpenClaw 等）的「1 主 4 子」AI 短剧制作多智能体系统。
- **核心特性**：
  - 导入即自动创建 5 个自带指令与分工的独立 Bot（单会话平台自动降级为主从角色切换模式）。
  - 内置 50 条去重后的短剧制作提示词（`P01—P50`）与「一条链关键词路由表」。
  - 双轨出片模式：支持 **API/本地模型自动出片**（即梦 / 可灵 / 阿里云百炼 / 本地部署模型 + FFmpeg 剪辑），也支持**外置网页软件手动生成 + 回传 Bot 验收**。

## 二、 目标架构：最新确认的「1 主 4 子」分工
注意：仓库早期版本采用的是“主 Bot 仅调度、Bot 4 管剪辑”，现已升级为以下更贴近真实流水线的新架构，**待同步更新到所有配置文件中**。

| 角色 | 代号建议 | 核心职责 | 专属提示词批次（目标拆分） |
| --- | --- | --- | --- |
| 主 Bot | `yuanyi-drama-director` | 直接与用户沟通、任务派单与资料传递、**后期剪辑合成**（调用 FFmpeg 拼接视频、叠加独白/音效/BGM/字幕） | `prompts/00_master_edit.md`（路由总控 + E01—E10） |
| Bot 1 | `sub-script` | 编写剧本 → 拆为影视剧本（保留分镜）→ 总结人物/道具/场景清单 → 输出 15s 九镜分镜提示词 | `prompts/01_bot1_script_shots.md`（S01—S10 + C01, C03—C10） |
| Bot 2 | `sub-assets` | 资产生成：人物**必须拆分为头部三视图 + 全身三视图**，以及场景空间基准图、道具多视角与状态版 | `prompts/02_bot2_assets.md`（A01—A10） |
| Bot 3 | `sub-visual-grid` | 生成 3×3 九宫格基准图（按 15 秒 9 个关键镜头排版与构图） | `prompts/03_bot3_grid.md`（C02 + P01—P03, P08—P09） |
| Bot 4 | `sub-animation` | 结合 Bot 1 分镜提示词分析 Bot 3 九宫格，生成每段 15 秒的动画（拆为 9 个 1—3s 衔接自然、无 BGM 的单镜） | `prompts/04_bot4_animation.md`（P04—P07） |
| 共用质检 | `shared` | Bot 3 & Bot 4 共用：参考图与生成结果的对照验收规则 | `prompts/shared_qa.md`（P10） |

### 课程与制作硬约束（所有 Bot 必须遵守）
- **成片每镜 1—3 秒、不超过 3 秒**；九镜组成 **15 秒**段落，时长必须复算。
- 视频生成阶段只含剧情所需对白、内心独白与音效，**严禁带背景音乐（BGM）**，配乐由主 Bot 后期另做。
- 内心独白跨镜时**人物嘴部必须闭合**，独白走独立连续音轨。
- 人物、场景、道具严格区分「基础身份」与「状态版本」（如湿衣、受伤、破损），严禁新建角色。

## 三、 已完成模块清单
- **自动建团与平台适配层**：
  - 根目录：`AGENTS.md`、`CLAUDE.md`、`team-manifest.yaml`、`README.md`
  - 原生子 Agent 声明：`.claude/agents/`（5 个 `.md` 文件）
  - 平台适配：`adapters/deepseek-bot/index.json`、`adapters/grok-bot/team.json`、`adapters/install.sh`
- **大脑与路由层**：
  - `skills/yuanyi-drama-director/SKILL.md`（主 Bot 调度协议）
  - `skills/yuanyi-drama-director/references/prompt-router.md`（50 条提示词关键词路由表 + 冲突消解表）
  - `skills/yuanyi-drama-*`（原有 5 套元一知识库 Skill）
- **执行层（音视频自动出片引擎）**：
  - `.env.example` & `tools/providers.py`（支持 `mock / jimeng / kling / bailian / local` 一键切换）
  - `tools/gen_image.py`、`tools/gen_video.py`、`tools/render_cut.py`（FFmpeg 自动拼接、压低 BGM、烧录 SRT）、`tools/mcp_server.py`

## 四、 当前未解决的 Bug 与待办任务（接手后优先处理）

### 优先级 P0：修复 Bot 2（资产生成）两大核心问题
- **问题 1（未生成实际资产）**：原 Skill 写着“默认输出文本方案”，导致 Bot 2 偷懒只给文字不调 `tools/gen_image.py`。
  - **修复要求**：删除“默认输出文本”和“可选执行”表述，强制 Bot 2 必须调用终端脚本生成真实 `.png` 文件，并校验文件落盘后才允许汇报完成。
- **问题 2（人物差异大、未锁词）**：缺少前置的人物特征分析与锁死步骤。
  - **修复要求**：强制 Bot 2 在生图前先在 `workspace/<剧名>/assets/character_lock.md` 落盘 6 项固定特征锚点（`FIXED_ANCHOR`：年龄性别、脸型五官、发型发色、固定服装配色、左右方位配饰、统一画风），先生成 `CHAR_001_head.png`（头部三视图），再以其为 `--ref` 生成 `CHAR_001_body.png`（全身三视图）；同时要求下游 Bot 3 / Bot 4 生成前必须读取 `character_lock.md` 并传入 `--ref`。
- **联调验证**：手动执行 `python tools/gen_image.py` 验证当前 `.env` 对应后端（百炼/即梦/可灵/本地/mock）是否畅通。

### 优先级 P1：按新分工分批拆分提示词并同步配置
- 扫描用户单独添加到 GitHub 仓库里的自定义提示词文件，结合现有 50 条提示词，按第二节的表格拆分为 `prompts/00_master_edit.md` 至 `prompts/04_bot4_animation.md` 及 `prompts/shared_qa.md`。
- 同步更新 `team-manifest.yaml`、`.claude/agents/*.md`、`adapters/` 下的 JSON 配置以及 `prompt-router.md` 的来源路径，确保每个 Bot 仅挂载自己专属批次的提示词，防止上下文污染。

## 五、 给接手 AI 的一键启动指令（直接复制发送）
```text
请先完整阅读根目录的 HANDOVER.md，然后全面扫描当前 short-drama-studio 仓库的文件（包括 team-manifest.yaml、.claude/agents/、skills/、tools/ 以及我单独添加的提示词文件）。

请严格按 HANDOVER.md 中的优先级依次执行：
1. 先排查并修复【P0】：彻底解决 Bot 2 不调用 tools/gen_image.py 生图，以及缺少 character_lock.md 人物锁词导致形象不一致的问题；并帮我测试运行一次 tools/gen_image.py 汇报结果。
2. 完成后执行【P1】：将仓库中的提示词按「1 主 4 子」新架构分批拆入 prompts/ 目录，并同步更新 team-manifest.yaml、.claude/agents/、adapters/ 和 prompt-router.md。

每完成一个优先级请先向我汇报改动清单和验证结果，再继续下一步。
```
