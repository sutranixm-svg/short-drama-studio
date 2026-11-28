# Short Drama Studio（元一 AI 短剧多智能体团队 v2.0）

> **1 个总控兼后期剪辑主 Bot ＋ 4 个专属子 Bot ＋ 62 条提炼提示词与实战技巧**，打通从剧本、人物锁词分级生图、3×3 九宫格切帧、15s 无 BGM 动画到 FFmpeg 混音成片的完整闭环。

本项目是一套开源、可一键导入 Claude Code、OpenClaw、DeepSeek Bot、Grok Bot 等主流 Agent 平台的多智能体短剧制作系统。支持 **API / 本地模型自动出片**（即梦 / 可灵 / 阿里云百炼 / 本地 ComfyUI + FFmpeg），也支持 **外置网页手动出图 + 回传质检** 双轨工作流。

## 核心特性

- **新版「1 主 4 子」一头一尾闭环架构**：主 Bot 负责前端派单与末端 FFmpeg 剪辑合成；中间 4 个子 Bot 各自只挂载专属 `prompts/0X_*.md` 批次，杜绝跨环节串台与上下文污染。
- **62 条去重提炼提示词 + 商业漫剧制作技巧库**：完整提炼自课程五大工具包（`P01–P50`）、大作业实战速查（`P51–P58`）与六部商业视频执行剧本工业母版（`P59–P62`：含 60s 四组九宫格结构、黄金前 3s 回望钩子、`50mm/85mm/65mm` 焦距递进矩阵、四类人声与同一 `TAKE` 跨镜源区间切分）。
- **人物形象双保险锁死**：强制前置落盘 `character_lock.md`（6 项 `FIXED_ANCHOR`），先生成 `CHAR_xxx_head.png`（头部三视图），再以其为 `--ref` 垫图生成 `CHAR_xxx_body.png`（全身三视图）；底层 `providers.py` 原生支持本地 `.png` 自动转 Base64 / Data URI 喂给百炼、可灵、即梦与本地模型。
- **九宫格自动切帧衔接**：内置 `tools/split_grid.py`，将 Bot 3 验收合格的 `3×3` 九宫格自动切分为 `shot_01.png`—`shot_09.png` 九张独立首帧，杜绝整张拼图直接平移的废片问题。

## 团队架构与专属提示词分工

```text
人类用户
   │
   ▼
yuanyi-drama-director（主Bot：前端路由派单 + 人工卡点 + 末端 render_cut.py 后期剪辑混音字幕）
   │  专属库：prompts/00_master_edit.md（路由总控 + E01—E10｜10条）
   ├── ① sub-script      · 剧本→影视剧本→全量资产清单→15s九镜词 · prompts/01_bot1_script_shots.md（22条）
   ├── ② sub-assets      · character_lock锁词→头/身三视图+场景道具 · prompts/02_bot2_assets.md（14条）
   ├── ③ sub-visual-grid · 3×3九宫格基准图 + split_grid切9帧      · prompts/03_bot3_grid.md + shared_qa.md（9+1条）
   └── ④ sub-animation   · 9段 1—3s 无BGM单镜动画生成             · prompts/04_bot4_animation.md + shared_qa.md（6+1条）
```

团队唯一真相源为 [`team-manifest.yaml`](team-manifest.yaml)，62 条关键词路由表位于 [`skills/drama-director/references/prompt-router.md`](skills/drama-director/references/prompt-router.md)。

## 快速开始

### 1. 一键注册到 Agent 平台

```bash
git clone https://github.com/sutranixm-svg/short-drama-studio.git
cd short-drama-studio
bash adapters/install.sh
```

- **Claude Code / OpenClaw**：运行 `bash adapters/install.sh --claude` 或 `--openclaw`。
- **DeepSeek Bot**：导入 [`adapters/deepseek-bot/index.json`](adapters/deepseek-bot/index.json)。
- **Grok Bot / 通用多智能体**：加载 [`AGENTS.md`](AGENTS.md)、[`team-manifest.yaml`](team-manifest.yaml) 与 [`adapters/grok-bot/team.json`](adapters/grok-bot/team.json)。

### 2. 配置自动出片引擎（可选默认 `mock` 零密钥干跑）

```bash
python -m pip install -r tools/requirements.txt
cp .env.example .env
```

支持一键切换 `IMAGE_PROVIDER` / `VIDEO_PROVIDER` 为 `mock` | `bailian`（阿里百炼）| `jimeng`（火山即梦）| `kling`（可灵 AI）| `local`（本地 ComfyUI/REST）。

### 3. 全链路脚本命令示例

```bash
# 1) Bot 2：锁词后先出头部三视图，再以头部为 --ref 出全身三视图
python tools/gen_image.py \
  --lock-file workspace/ep01/assets/character_lock.md \
  --ratio 16:9 \
  --prompt "13岁古风少年，鹅蛋脸浓眉大眼，乌黑短碎发扎小马尾，头部正侧背三视图" \
  --out workspace/ep01/assets/CHAR_001_head.png

python tools/gen_image.py \
  --lock-file workspace/ep01/assets/character_lock.md \
  --ref workspace/ep01/assets/CHAR_001_head.png \
  --ratio 16:9 \
  --prompt "严格保持参考图同一张脸，棕色粗麻短褐配兽皮护腕短靴，完整全身正侧背三视图" \
  --out workspace/ep01/assets/CHAR_001_body.png

# 2) Bot 3：生成 3×3 九宫格并切分为 9 张独立单镜首帧
python tools/gen_image.py \
  --ref workspace/ep01/assets/CHAR_001_body.png \
  --ratio 9:16 \
  --prompt "3x3九宫格剧情基准图，对应1-9镜静态瞬间" \
  --out workspace/ep01/grid_3x3.png

python tools/split_grid.py \
  --grid workspace/ep01/grid_3x3.png \
  --out-dir workspace/ep01/frames

# 3) Bot 4：逐镜生成 1—3s 无 BGM 单镜视频
python tools/gen_video.py \
  --first-frame workspace/ep01/frames/shot_01.png \
  --duration 2.0 \
  --prompt "人物缓慢抬头望向远山，嘴唇轻闭静止，仅山风声，无BGM" \
  --out workspace/ep01/clips/shot_01.mp4

# 4) 主 Bot：拼接九镜视频、铺设连续独白音轨、混入压低音量的 BGM 与字幕
python tools/render_cut.py \
  --clips workspace/ep01/clips/shot_01.mp4 workspace/ep01/clips/shot_02.mp4 \
  --out workspace/ep01/final_cut.mp4
```

## 项目目录结构

```text
.
├── team-manifest.yaml           # 1主4子唯一真相源（v2.0）
├── prompts/                     # 按角色隔离的 62 条提示词与制作技巧库
│   ├── 00_master_edit.md        # 主Bot：总控精要 + 后期剪辑配乐（E01–E10）
│   ├── 01_bot1_script_shots.md  # Bot 1：剧本 + 资产拆单 + 九镜分镜（22条）
│   ├── 02_bot2_assets.md        # Bot 2：锁词 + 头/身三视图 + 场景道具（14条）
│   ├── 03_bot3_grid.md          # Bot 3：3×3九宫格构图与局部修图（9条）
│   ├── 04_bot4_animation.md     # Bot 4：15s九镜无BGM动画与四类人声（6条）
│   └── shared_qa.md             # Bot 3 & 4 共用：参考图对照验收（P10）
├── .claude/agents/              # 5 个独立子 Agent 声明（含工具权限）
├── skills/                      # 角色执行协议与 62 条关键词路由表
├── adapters/                    # Claude / OpenClaw / DeepSeek / Grok 适配层
├── tools/                       # gen_image / split_grid / gen_video / render_cut / MCP
├── docs/                        # 验收清单与多平台兼容说明
└── HANDOVER.md                  # 架构演进与交接说明文档
```

## 许可证

MIT License（详见 [`LICENSE`](LICENSE)）。
