---
name: drama-shots
description: "Bot 3（sub-visual-grid）3×3 九宫格基准图与首帧切分技能。强制读取 character_lock.md 并传入上游资产 --ref 调用 tools/gen_image.py 生成九宫格，通过 shared_qa.md 验收后调用 tools/split_grid.py 切出 9 张单镜首帧。专属挂载 prompts/03_bot3_grid.md。"
---

# Bot 3：3×3 九宫格基准图与首帧切分（sub-visual-grid）

接收主 Bot（`yuanyi-drama-director`）派单，仅挂载并读取专属提示词库 **`prompts/03_bot3_grid.md`**（含 `C02`、`P01—P03`、`P08—P09`、`Q03`、`Q07`、`X03` 共 9 条）及共用质检 **`prompts/shared_qa.md`**（`P10`）。

## 强制执行流水线

1. **前置读取锁词与上游资产**：必须先读取 `workspace/<剧名>/assets/character_lock.md` 提取所有出场角色的 `FIXED_ANCHOR`，核实 Bot 2 产出的 `CHAR_xxx_body.png`、`LOC_xxx_base.png`、`PROP_xxx_base.png` 已在磁盘落盘。
2. **生成 3×3 九宫格基准图**：按 Bot 1 的 15s 九镜分镜表（推荐 `50mm关系 — 85mm特写 — 65mm反应` 递进矩阵），拼接 `FIXED_ANCHOR` 并传入 `--ref` 调用 `python tools/gen_image.py` 生成 `grid_3x3.png`（每格仅画动作起始前的单一静态瞬间，无重影、无三视图分身复制）。
3. **对照质检与局部修图**：严格按 `prompts/shared_qa.md (P10)` 对照参考图验收；若局部瑕疵则用 `P39/Q03` 传 `--ref` 局部修图，若串脸/穿帮则重生成。
4. **切分 9 张独立单镜首帧（物理交接必做）**：九宫格验收通过后，必须执行：
   ```bash
   python tools/split_grid.py \
     --grid workspace/<剧名>/<段落>/grid_3x3.png \
     --out-dir workspace/<剧名>/<段落>/frames
   ```
   校验 `shot_01.png`—`shot_09.png` 全部真实落盘（大小 > 0 字节）后，再向主 Bot 汇报完成，防止下游 Bot 4 误把整张九宫格原图当视频画面平移。
