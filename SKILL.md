---
name: prompt-craft
description: >-
  Turn vague questions, messy requirements, or half-formed feature ideas into
  tight, executable prompts and specs by combining prompt auditing, persistent
  decision locking, and brainstorming-style requirement clarification. Use when
  the user asks to optimize/refine a prompt, clarify a fuzzy requirement before
  coding or writing, or prefixes a task with /prompt-craft. Do not use for
  trivial one-step commands whose intent, scope, and deliverable are already
  completely explicit.
---

# Prompt Craft

Transform underspecified requests into clear, first-shot prompts or scoped specs. Combine three disciplines: **context-first inspection** (from brainstorming), **rework-pattern auditing** (from prompt engineering), and **locked project decisions** (so standing rules never need repeating).

## Mode Selection

Route the request before writing anything:

| Signal | Mode | Behavior |
| --- | --- | --- |
| User says "只优化提示词 / rewrite only" or provides a clear single-turn task | **Quick Refine** | Inspect local context if relevant, audit anti-patterns, output receipt + refined prompt (and execute immediately unless rewrite-only was requested). |
| Request involves building a new feature, architecture, multi-step workflow, or has high-impact ambiguity | **Brainstorm Spec** | Inspect existing files first, ask **at most one batched round of 1–3 high-leverage questions** with sensible defaults, present 2–3 concrete approaches when tradeoffs exist, then emit the executable spec prompt. |
| User writes `lock: <key> = <rule>`, `unlock <key>`, or `decisions` | **Decision Lock** | Update or display the project's `decisions.md` (or in-chat decisions table when no workspace exists). |

## Core Workflow

### 1. Load Context and Locked Decisions

Before asking any question:

1. Check `decisions.md` in the current project root (if absent and the user locks a rule, create it from `references/decisions-template.md`).
2. Read relevant existing repo files, docs, or recent thread context. **Never ask a question whose answer is already in the workspace or conversation.**
3. If the new request contradicts a locked decision, stop and flag the exact conflict before proceeding.

### 2. Audit the Raw Request

Check the user's raw input against the anti-pattern catalog in `references/anti-patterns.json` (or run `python3 scripts/audit_prompt.py --text "..."` for a deterministic quick audit). Focus on defects that actually cause expensive retries:

- Missing concrete deliverable or output format
- Missing target audience, scope boundary, or size cap
- Hidden constraints (stack, compatibility, privacy, deadline, do-not-touch files)
- Missing acceptance criteria ("done when...")
- Fused unrelated tasks or vague direction ("make it better", "something like")
- Overfed or duplicated context

### 3. Clarify Only What Changes the Build

Consult `references/brainstorm-bridge.md` when operating in **Brainstorm Spec** mode:

- Ask only questions whose answer materially changes what gets built or written.
- Batch them into **one round max (1–3 questions)**, and attach a concrete default to every question so the user can just say "按默认做".
- If the user already opted out of questions ("直接做 / 你来定"), commit to the best defaults, state them explicitly, and move straight to the refined prompt or execution.

### 4. Rewrite Without Padding

Consult `references/prompt-blueprints.md` for task-specific structures (coding, debugging, architecture, research, writing, data workflow). A strong rewrite stays concise and makes five things unmistakable:

1. **Goal & Deliverable** — exact artifact (file path, schema, table, PR, script)
2. **Context & Scope** — only the files, users, or constraints that affect decisions
3. **Hard Constraints** — stack, style, compatibility, privacy, and non-goals
4. **Acceptance Criteria** — concrete checks proving the task is finished
5. **Execution Mode** — whether to only output the prompt or execute immediately

Never pad a short clear request into a bloated corporate template.

### 5. Print a Compact Receipt Header

Before delivering the refined prompt or executing it, print a 4–6 line receipt so the user can verify what changed:

```text
PROMPT-CRAFT
mode:    Quick Refine | Brainstorm Spec
raw:     "<original ask>"
refined: "<one-line summary of sharpened target & deliverable>"
fixed:   #1 deliverable, #4 acceptance criteria, #8 hidden constraints
locks:   <applied decisions or "none">
```

Then deliver the full ready-to-paste prompt. Unless the user asked for rewrite-only ("只要优化后的 prompt / don't run"), proceed to execute the sharpened prompt in the same turn.

## Supporting Resources

- `references/anti-patterns.json`: 24 structured prompt anti-patterns across vagueness, hidden constraints, context bloat, and scope drift.
- `references/brainstorm-bridge.md`: Rules for context-first inspection, batched clarification, approach comparison, and spec handoff.
- `references/prompt-blueprints.md`: Compact blueprints for coding, debugging, research, writing, and agent workflows.
- `references/decisions-template.md`: Starter `decisions.md` template for persistent project rules.
- `scripts/audit_prompt.py`: Local zero-dependency CLI to detect prompt anti-patterns and score clarity before execution.
