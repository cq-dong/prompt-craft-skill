# prompt-craft-skill

把一句模糊提问或半成品想法，自动重构为**一次命中的可执行 Prompt / 需求规格**的通用 Agent Skill。兼容 **Claude Code**、**Codex**、**Cursor** 等支持 `SKILL.md` 规范的 AI 编程与写作助手。

## 设计思路

`prompt-craft-skill` 将两套被广泛验证的实践合二为一：

1. **提示词工程与反模式审计**（参考 `promptmaster-skill` 等开源方案）：在动手前先扫描 24 类常见返工坏味道（无明确交付物、无验收标准、隐藏约束、把多件事揉成一句、废话人设堆砌等），并给出紧凑的改动回执。
2. **Brainstorming 需求澄清纪律**（参考 `superpowers:brainstorming`）：遇到复杂功能或架构设计时，先读当前仓库上下文再提问，最多提 **1 轮 1–3 个高杠杆问题**，且每题都带推荐默认值；不反复拉扯，确认后直接落成可执行规格。
3. **持久化决策锁（`decisions.md`）**：用 `lock: key = rule` 锁定团队或个人长期偏好（语言、技术栈、隐私边界、代码风格），后续每轮自动套用；一旦新指令与已有规则冲突，立刻显式提示而不是悄悄违背。

## 目录结构

```text
prompt-craft-skill/
├── SKILL.md                        # Skill 主入口（渐进披露）
├── references/
│   ├── anti-patterns.json          # 24 条提示词返工反模式清单
│   ├── brainstorm-bridge.md        # 复杂需求澄清与方案对比协议
│   ├── prompt-blueprints.md        # 5 类任务精简模板（编码/Debug/调研/写作/Skill）
│   └── decisions-template.md       # 项目级决策锁模板
├── scripts/
│   └── audit_prompt.py             # 零依赖本地 Prompt 诊断与评分 CLI
├── examples/
│   └── before-after.md             # 真实前后对比样例
├── tests/
│   └── test_audit_prompt.py        # 单元测试
└── install.sh                      # 一键软链安装到 Claude Code / Codex
```

## 快速安装

```bash
git clone https://github.com/cq-dong/prompt-craft-skill.git
cd prompt-craft-skill

# 同时安装到 ~/.claude/skills/prompt-craft 和 ~/.codex/skills/prompt-craft
./install.sh

# 或仅安装到其中一个宿主
./install.sh --claude
./install.sh --codex
```

## 使用方式

### 在对话中调用

- **轻量润色并直接执行**：
  `/prompt-craft 帮我把导出脚本改快点，顺便处理语音解码失败`
- **只输出优化后的 Prompt（不执行）**：
  `/prompt-craft 只优化提示词不执行：我想做一个给运营部长用的微信项目看板`
- **锁定长期偏好**：
  `lock: language = 中文文档，英文代码标识符`
  `lock: privacy = 禁止把任何本地密钥或真实聊天记录提交进仓库`

### 本地命令行诊断

```bash
python3 scripts/audit_prompt.py --text "帮我优化一下这个看板，大概弄好看一点"
python3 scripts/audit_prompt.py --text "帮我做一个多群微信看板系统" --json
```

## 测试

```bash
python3 -m unittest discover -s tests -v
```

## 关联项目

- [wechat-sync-kit](https://github.com/cq-dong/wechat-sync-kit)：本地微信数据增量采集、讨论总结与事件追踪、语音导出工具包（MCP + CLI + Skill）
- [claude-command-board](https://github.com/cq-dong/claude-command-board)：面向 Claude Code 的全局项目进展看板与微信联动总控台（Web + CLI + Skill）

三者配套安装与端到端实测指南见 `claude-command-board` 仓库中的 [DELIVERY.md](https://github.com/cq-dong/claude-command-board/blob/main/DELIVERY.md)。

## License

[MIT](LICENSE)
