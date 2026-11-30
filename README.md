# Short Drama Studio（AI 短剧多智能体制作系统 v2.1）

> **给人类创作者看的说明文档** · 如果你是 AI Agent / 自动化编码助手，请直接阅读机器协议：[`AGENTS.md`](AGENTS.md)

**1 个总控兼后期剪辑主 Bot ＋ 4 个专属子 Bot ＋ 62 条实战提示词**，打通从「一句话创意 → 分场微戏核剧本（9s/15s）→ 人物锁词资产 → 独立高清首帧九宫格 → 首尾帧衔接视频 → 商业短剧成片」的完整闭环。

---

## 一、整体系统架构图

```mermaid
flowchart TD
    User["人类创作者 (提想法 / 5个卡点把关)"] --> Director["主 Bot: yuanyi-drama-director (总控派单 + 人工卡点 + 后期剪辑)"]

    subgraph Pipeline["五阶段串行流水线 (每阶段人工确认后推进)"]
        direction LR
        B1["① sub-script (Bot 1)<br/>分场微戏核拆解 + 9s/15s 九镜衔接链"]
        B2["② sub-assets (Bot 2)<br/>character_lock 锁词 + 头/身三视图 + LOC/PROP"]
        B3["③ sub-visual-grid (Bot 3)<br/>9张同画幅高清首帧 + 3x3 总览图"]
        B4["④ sub-animation (Bot 4)<br/>真实图生视频 + FL2V 首尾帧衔接 (无BGM)"]
        B5["⑤ 主 Bot 后期剪辑<br/>Concat MCP / FFmpeg 动势硬切 + 连续音床"]
        B1 --> B2 --> B3 --> B4 --> B5
    end

    Director --> B1
    B5 --> Output["交付成片 MP4 + 可精修 Concat 工程"]

    subgraph Knowledge["上下文隔离知识库 (prompts/)"]
        P0["00_master_edit.md (10条)"]
        P1["01_bot1_script_shots.md (22条)"]
        P2["02_bot2_assets.md (14条)"]
        P3["03_bot3_grid.md + shared_qa.md (9+1条)"]
        P4["04_bot4_animation.md + shared_qa.md (6+1条)"]
    end

    P0 -.-> Director
    P1 -.-> B1
    P2 -.-> B2
    P3 -.-> B3
    P4 -.-> B4

    subgraph Engines["底层执行引擎 (本地优先 / 云端可选)"]
        LLM["文本 LLM (OpenRouter / DeepSeek / Ollama)"]
        IMG["图像引擎 (ComfyUI FLUX / 百炼 / 即梦)"]
        VID["视频引擎 (ComfyUI MiniMax H3 FL2V / 可灵 / 即梦)"]
        EDIT["剪辑引擎 (Concat MCP 无头引擎 / FFmpeg)"]
    end

    B1 -.-> LLM
    B2 -.-> IMG
    B3 -.-> IMG
    B4 -.-> VID
    B5 -.-> EDIT
```

---

## 二、核心设计理念（为什么这样拆）

| 痛点 | 本系统解决方案 |
| :--- | :--- |
| **把整集硬塞进 15 秒、或 15 秒硬切 9 个 1 秒碎镜** | **15 秒微场 · 5/6 镜长呼吸原则**：先将整集拆成 3～4 个独立 15 秒微场次，每场默认 **5 镜（每镜 2.5–3.5s）** 或 **6 镜 2×3 宫格（每镜 2.2–3.0s）**，匹配市面 15s 视频 AI 上限且让每个动作完整演完。 |
| **切镜生硬、盘坐瞬移站起、正面突脸、切点顿感** | **全链导演约束 ＋ 运动曲线去顿精裁**：每镜强制绑定 `posture_state` 姿态锁、`cut_from_prev` 转场链、3/4 侧颜防突脸与同景别 FL2V 衔接；后期自动扫描运动曲线裁去 FL2V 尾部僵帧与重复接缝帧。 |
| **角色跨镜换脸、男变女、穿错衣服** | **人物锁词双保险**：强制先落盘 `character_lock.md`（6 项 `FIXED_ANCHOR`），先出头部三视图再垫图出全身三视图；特写镜自动剔除全身长袍/全景大树锚点，杜绝景别污染。 |
| **廉价 PPT 转场与底噪割裂感** | **商业短剧剪辑规范**：80%+ 采用干净动势硬切（仅在大场景切换留 1～2 处 0.16s 极短柔叠），静音 AI 单镜底噪，铺设贯通全片的连续氛围音床 / 自定义 BGM（L/J-Cut）。 |
| **假视频 / 静态图凑数** | **一票否决红线**：阶段④必须调用真实 AI 图生视频模型，绝对禁止用静态图片拉长或 `zoompan` 缩放平移冒充视频。 |

---

## 三、快速上手

### 1. 导入任意 AI Agent 平台

```bash
git clone https://github.com/sutranixm-svg/short-drama-studio.git
cd short-drama-studio
bash adapters/install.sh
```

- **Claude Code / OpenClaw**：`bash adapters/install.sh --claude` 或 `--openclaw`
- **DeepSeek Bot**：导入 [`adapters/deepseek-bot/index.json`](adapters/deepseek-bot/index.json)
- **Grok Bot / 通用多智能体**：加载 [`AGENTS.md`](AGENTS.md) 与 [`team-manifest.yaml`](team-manifest.yaml)

### 2. 配置出片引擎（支持本地 ComfyUI / 云端 API / `mock` 干跑）

```bash
python -m pip install -r tools/requirements.txt
cp .env.example .env
```

支持切换 `IMAGE_PROVIDER` / `VIDEO_PROVIDER`：`mock` | `bailian`（阿里百炼）| `jimeng`（火山即梦）| `kling`（可灵 AI）| `local`（本地 ComfyUI）。

### 3. 五步创作工作流

1. **① 想法与分场剧本**：说出一句话故事 → 拆成 3～4 个微场次 → 选定当前微场与时长（9s / 15s）并核对 9 镜衔接表。
2. **② 全量视觉资产**：锁定 `character_lock.md` → 按「先头后身」生成角色三视图/表情组 + 空场景（`LOC`）+ 白底道具（`PROP`）。
3. **③ 九宫格高清首帧**：逐镜生成 9 张与成片同画幅、零黑框的高清首帧并拼合 `3×3` 总览图，肉眼验收无穿帮。
4. **④ 单镜真实动画**：调用真实图生视频模型（支持 FL2V 首尾帧无缝衔接）生成 9 段无 BGM 动画并净化音轨。
5. **⑤ 商业剪辑成片**：通过 Concat MCP（保留 `.concat` 工程可进桌面端精修）或 FFmpeg 合成动势硬切＋连续音床/自定义 BGM 成片。

---

## 四、项目目录导航

```text
short-drama-studio/
├── README.md                    # 人类阅读指南（本文件）
├── AGENTS.md                    # AI Agent 机器执行协议（自动部署 + 硬约束）
├── CLAUDE.md                    # Claude Code 入口说明
├── team-manifest.yaml           # 「1主4子」团队唯一真相源
├── prompts/                     # 上下文隔离提示词库（62 条）
│   ├── 00_master_edit.md        # 主 Bot：调度总控 + 商业短剧剪辑与混音（10条）
│   ├── 01_bot1_script_shots.md  # Bot 1：分场微戏核剧本 + 9s/15s 衔接分镜（22条）
│   ├── 02_bot2_assets.md        # Bot 2：锁词 + 先头后身三视图 + 场景道具（14条）
│   ├── 03_bot3_grid.md          # Bot 3：同画幅首帧 + 3×3 九宫格 + 特写隔离（9条）
│   ├── 04_bot4_animation.md     # Bot 4：真实 AI 视频 + FL2V 首尾帧 + 防乱码（6条）
│   └── shared_qa.md             # Bot 3 & 4 共用：实图/实片对照验收门禁（P10）
├── .claude/agents/              # 5 个独立子 Agent 声明与工具权限
├── skills/                      # 角色执行技能与 62 条关键词路由表
├── adapters/                    # Claude / OpenClaw / DeepSeek / Grok 平台适配
├── tools/                       # gen_image / split_grid / gen_video / render_cut / MCP
└── docs/                        # 验收清单与生态兼容说明
```

## 许可证

MIT License（详见 [`LICENSE`](LICENSE)）。
