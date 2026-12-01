# Brainstorm Bridge

Use this protocol whenever a request is non-trivial (new feature, multi-file tool, product design, architecture choice) and optimizing the prompt alone would leave major design decisions guessed.

## 1. Inspect Before Asking

Read the workspace first:
- Existing directory layout, `README.md`, `AGENTS.md`, `CLAUDE.md`, `decisions.md`
- Relevant source files, tests, and recent git history

Extract every fact that is already decided. Never ask the user about tech stack, naming conventions, or existing data schemas when the repo already shows them.

## 2. High-Leverage Question Filter

A question is worth asking only if:
1. Neither the prompt nor the workspace answers it.
2. Two reasonable answers would produce materially different implementations.

Keep questions to **one round maximum, 1–3 items**, and always supply a recommended default in parentheses:

```markdown
1. **数据存储方式**：用本地 SQLite 还是纯 JSON？（默认：SQLite，方便增量去重和筛选）
2. **输出形态**：单文件 HTML 还是带本地服务的 Web 看板？（默认：本地服务 + 交互看板）
```

If the user replies "你决定 / 直接做", lock the recommended defaults, state them briefly, and proceed without another confirmation round.

## 3. Approach Comparison (For Non-Trivial Builds)

When there are genuinely different ways to build the solution, sketch 2–3 concrete approaches in 2–3 lines each:
- What it builds
- Key tradeoff (speed vs flexibility, zero-dependency vs rich ecosystem)
- Which one you recommend and why

## 4. Handoff Into Executable Spec Prompt

Once the direction is clear, collapse the brainstorming result into a single clean execution prompt containing:
- Objective and target user
- Concrete deliverables and file layout
- Functional scope and explicit non-goals
- Constraints and locked decisions
- Verification checklist (commands, tests, edge cases)
