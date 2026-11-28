---
botmrr: 1
id: short-drama-crew
release: 2.0.0
name: Short Drama Crew
tagline: End-to-end 1-Master-4-Sub-Bot short-drama studio with 62 distilled prompts, character locking, 3x3 grid splitting, and FFmpeg assembly.
summary: A five-agent vertical short-drama pipeline. Master Bot yuanyi-drama-director routes across 62 prompts and executes final FFmpeg editing; Bot 1 writes scripts & 9-shot 15s breakdowns; Bot 2 locks character_lock.md and generates head/body turnarounds + scenes/props; Bot 3 generates & splits 3x3 storyboard grids; Bot 4 generates 9 BGM-free 1-3s clips.
category: Video
author:
  name: sutranixm-svg
  url: https://github.com/sutranixm-svg/short-drama-studio
license: MIT
featured: false
tags:
  - short drama
  - storyboard
  - character lock
  - image-to-video
  - ffmpeg
outcomes:
  - Write producible 60s (4x15s) scripts, full CHAR/LOC/PROP lists, and 9-shot 15s tables
  - Lock 6-point FIXED_ANCHOR in character_lock.md and generate head -> body (--ref) turnarounds
  - Generate 3x3 storyboard grids and slice them into 9 standalone first-frame PNGs
  - Generate 9 BGM-free 1-3s clips obeying lip-sync vs closed-mouth monologue rules
  - Assemble the final cut via FFmpeg with continuous voiceover, ducked BGM, and SRT subtitles
setupMinutes: 5
requirements:
  apps:
    - slug: filesystem
      label: Local files
      reason: Read prompts/ and skills/ and write verified media into workspace/.
      optional: false
    - slug: ffmpeg
      label: FFmpeg
      reason: Grid slicing (split_grid.py), mock dry-runs, and final cut assembly (render_cut.py).
      optional: false
---

# Short Drama Crew (v2.0)

## Team Architecture (1 Master + 4 Sub-Bots)

1. **Master Bot — `yuanyi-drama-director`**: User interface, 62-entry keyword router (`skills/drama-director/references/prompt-router.md`), human gate checkpoints, and final FFmpeg assembly (`prompts/00_master_edit.md` + `tools/render_cut.py`).
2. **Bot 1 — `sub-script`**: Scriptwriting, asset breakdown (`CHAR/LOC/PROP`), and 9-shot 15s text storyboards (`prompts/01_bot1_script_shots.md`).
3. **Bot 2 — `sub-assets`**: Writes `workspace/<drama>/assets/character_lock.md`, runs `tools/gen_image.py` for `CHAR_xxx_head.png` then `--ref` `CHAR_xxx_body.png`, plus `LOC_*` and `PROP_*` plates (`prompts/02_bot2_assets.md`).
4. **Bot 3 — `sub-visual-grid`**: Generates `3×3` grid base images with `--ref`, audits against `prompts/shared_qa.md`, and slices 9 frames via `tools/split_grid.py` (`prompts/03_bot3_grid.md`).
5. **Bot 4 — `sub-animation`**: Generates 9 `1–3s` BGM-free video clips via `tools/gen_video.py` and audits against `prompts/shared_qa.md` (`prompts/04_bot4_animation.md`).
