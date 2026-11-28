#!/usr/bin/env bash
set -e

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
echo "正在安装元一AI短剧多智能体团队（新版1主4子 + 62条分批提示词）..."

# 1. 链接到 Claude Code 全局技能与子Agent目录
if [ -d "$HOME/.claude" ] || [ "${1:-}" = "--claude" ]; then
  mkdir -p "$HOME/.claude/skills" "$HOME/.claude/agents"
  for skill_dir in "$REPO_ROOT"/skills/*; do
    [ -d "$skill_dir" ] && ln -sfn "$skill_dir" "$HOME/.claude/skills/$(basename "$skill_dir")"
  done
  # 清理旧版已废弃的子Agent软链，注册最新 5 个独立 Bot
  rm -f "$HOME/.claude/agents/director.md" "$HOME/.claude/agents/sub-visual.md" "$HOME/.claude/agents/sub-edit.md"
  for agent_file in "$REPO_ROOT"/.claude/agents/*.md; do
    [ -f "$agent_file" ] && ln -sfn "$agent_file" "$HOME/.claude/agents/$(basename "$agent_file")"
  done
  echo "[OK] 已注册 6 个 Skill 与 5 个独立 Bot（yuanyi-drama-director + sub-script / sub-assets / sub-visual-grid / sub-animation）到 ~/.claude/"
fi

# 2. 链接到 OpenClaw 全局技能目录
if [ -d "$HOME/.openclaw" ] || [ "${1:-}" = "--openclaw" ]; then
  mkdir -p "$HOME/.openclaw/skills"
  for skill_dir in "$REPO_ROOT"/skills/*; do
    [ -d "$skill_dir" ] && ln -sfn "$skill_dir" "$HOME/.openclaw/skills/$(basename "$skill_dir")"
  done
  echo "[OK] 已注册 6 个 Skill 到 ~/.openclaw/skills/"
fi

echo "安装完成！请在你的 Bot 中输入：初始化短剧团队"
