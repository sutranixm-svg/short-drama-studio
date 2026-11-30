# AI AGENT EXECUTION PROTOCOL (`AGENTS.md` · Machine-Readable Spec v2.1)

> **Audience**: AI Coding Assistants & Multi-Agent Orchestrators ONLY.
> **Human documentation**: See [`README.md`](README.md).

## 1. Source of Truth & Bootstrap
1. Parse [`team-manifest.yaml`](team-manifest.yaml) as the single source of truth for agent IDs, prompt bindings (`prompts/00_*.md`..`04_*.md` + `shared_qa.md`), and tool permissions.
2. Parse [`skills/drama-director/references/prompt-router.md`](skills/drama-director/references/prompt-router.md) for the 62-prompt (`P01`–`P62`) routing table.
3. **Strict Context Isolation**: Each sub-agent MUST load ONLY its own bound `prompts/0X_*.md` file. Never dump all 62 prompts into one context window.

## 2. Agent Topology & Data Contracts

```mermaid
flowchart LR
    M["yuanyi-drama-director<br/>(Router + Human Gates + Stage 5 Cut)"]
    B1["sub-script<br/>(Stage 1)"]
    B2["sub-assets<br/>(Stage 2)"]
    B3["sub-visual-grid<br/>(Stage 3)"]
    B4["sub-animation<br/>(Stage 4)"]

    M -->|"idea + phase0"| B1
    B1 -->|"plan.json (episode_scenes + 9 shots chain)"| B2
    B2 -->|"character_lock.md + CHAR/LOC/PROP PNGs"| B3
    B3 -->|"shot_01..09.png (same-aspect) + grid_3x3.png"| B4
    B4 -->|"shot_01..09.mp4 (real AI video, BGM-free)"| M
```

| Agent ID | Stage | Prompt Files (Exclusive) | Required Input Artifacts | Required Output Artifacts | Allowed Scripts |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `yuanyi-drama-director` | 0 & 5 | `prompts/00_master_edit.md` | User brief / Stage 4 `shot_01..09.mp4` | Routing dispatch / `final_cut.mp4` + `.concat` project | `tools/render_cut.py` |
| `sub-script` | 1 | `prompts/01_bot1_script_shots.md` | User idea + `phase0` (`aspect_ratio`, `style`, `unit_duration_sec`) | `episode_scenes` (3–4 micro-scenes), `CHAR/LOC/PROP` list, 9-shot continuity table | None (text/JSON only) |
| `sub-assets` | 2 | `prompts/02_bot2_assets.md` | Stage 1 asset list | `character_lock.md` (`FIXED_ANCHOR`), `CHAR_head.png` → `--ref` `CHAR_body.png` → `CHAR_expr.png`, `LOC_base.png`, `PROP_base.png` | `tools/gen_image.py` |
| `sub-visual-grid` | 3 | `prompts/03_bot3_grid.md`, `prompts/shared_qa.md` | `character_lock.md`, Stage 1 9-shot table, Stage 2 refs | 9 same-aspect borderless HD `shot_01..09.png` + `grid_3x3.png` | `tools/gen_image.py`, `tools/split_grid.py` |
| `sub-animation` | 4 | `prompts/04_bot4_animation.md`, `prompts/shared_qa.md` | `character_lock.md`, Stage 1 9-shot chain, `shot_01..09.png` | 9 real AI `shot_01..09.mp4` (BGM-free, verified via `ffprobe`) | `tools/gen_video.py` |

## 3. Non-Negotiable Hard Constraints (Veto Rules)

### Stage 1 — Micro-Scene & Continuity Chain (15s · 5/6 Shots)
- **NO whole-episode compression & NO 1-second micro-cuts**: Never cram an entire episode into 15s, and never cram 9 one-second clips into 15s. Split into 3–4 continuous 15s `episode_scenes`; each 15s scene uses **5 shots (default, 2.5–3.5s/shot)** or **6 shots (2×3 grid, 2.2–3.0s/shot)** so every beat completes its full physical arc and matches mainstream 15s AI video caps without chopping half the animation.
- **Mandatory per-shot continuity fields**: Every shot MUST specify `cut_from_prev`, `camera_move`, `action_start`, `action_end` (in-frame state only; no off-screen body parts copied from previous shot), `axis_lock`, and `posture_state` (`seated_cross_legged` / `rising_from_seated` / `standing` / `walking` / `none`). Never teleport from seated to standing mid-scene, never draw a rising shot's first frame already upright, and never hard-cut directly from full-body wide shot to a front-facing staring-at-camera eye close-up (use three-quarter off-camera gaze).

### Stage 2 & 3 — Visual Identity & Framing Isolation
- **Lock before draw**: Write `character_lock.md` (6-point `FIXED_ANCHOR`) before any image call; generate `head` before `body` (`--ref head`).
- **Empty-scene isolation**: Never inject `CHAR` anchors into pure scenery/prop shots.
- **Close-up & macro isolation**:
  - For `65mm/85mm/100mm` close-ups, NEVER inject full panoramic `LOC` anchors (e.g., giant tree / whole village).
  - For eye/hand extreme close-ups, STRIP full-body/clothing/legs/robes tags from `CHAR` anchor to prevent superimposed mini-figures.
- **Same-aspect HD frames**: Prefer generating 9 borderless same-aspect HD keyframes (`512×896` for 9:16) and composing `grid_3x3.png`, rather than stretching low-res 1:1 grid crops.

### Stage 4 — Real AI Video & Audio Gate
- **ABSOLUTE BAN on fake video**: Must invoke a real AI I2V/FL2V model (`minimax_h3`, `kling`, `jimeng`, `bailian`, etc.) with per-shot `camera_move` + `action_start → action_end` + `axis_lock`. **NEVER** stretch static images with FFmpeg `-loop 1` or simulate motion with `zoompan` / Ken Burns. If video engine is offline, fail cleanly with `blocked`.
- **FL2V frame chaining**: On FL2V-capable models (e.g., MiniMax H3 `first_frame + last_frame`), chain ONLY adjacent same-scale wide/medium continuous shots via `prev_last_frame → curr_target_frame`. NEVER chain macro/hand/eye close-ups into medium/wide shots (prevents mid-transition face-morph jump-scares).
- **Anti-garble audio rule**: On AV diffusion models (MiniMax H3), NEVER mix Chinese/English or write negative speech triggers (`NO dialogue`, `NO singing`, `mouth`); strip native audio on silent/monologue/ambience shots and forbid BGM in Stage 4.
- **Stability window**: MiniMax H3 must run `≥ 8 steps` and `≥ 73 frames` (`17k+5` grid).

### Stage 5 — Pro Short-Drama Cut & Verification
- **Cut discipline**: 80%+ clean Cut-on-Action hard cuts obeying `cut_from_prev`; at most 1–2 short clean dissolves (`0.16–0.20s`) at major act shifts. NEVER spam `blur-dissolve` or `light-leak` on every cut.
- **Automatic stalled-frame & FL2V-seam trimming**: Scan per-clip motion activity and trim dead frozen FL2V tails (0.5–1.0s post-arrival stalls) + 0.08s duplicate seam heads; disable heavy stabilization on large-motion FL2V clips so motion flows seamlessly without pauses.
- **Audio discipline**: Mute silent/non-dialogue clips (NEVER run loudness normalization on silent floor); lay a single continuous ambience/BGM bed across all cuts (L/J-Cut).
- **Real file verification**: Every image/video artifact MUST be verified on disk (`size > 0`, valid dimensions/`ffprobe`, and visually inspected before reporting pass). Never claim pass without reading actual artifacts.

## 4. Human Gate & Minimal Rework Protocol
- Only `yuanyi-drama-director` communicates with the human user.
- Stop at each of the 5 human gates for approval before advancing.
- On QA defect, output `【可留用】 | 【需修改】 | 【需重生成】` with exact shot/panel index and repair ONLY the failing shot/asset rather than discarding passing work.
