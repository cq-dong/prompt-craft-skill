#!/usr/bin/env python3
"""Lightweight deterministic auditor for raw prompts and requirement asks."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


CATALOG_PATH = Path(__file__).resolve().parent.parent / "references" / "anti-patterns.json"

DELIVERABLE_RE = re.compile(
    r"(?:脚本|文件|文档|表格|清单|看板|网页|页面|接口|函数|模块|skill|readme|json|csv|html|markdown|pr|report|table|script|cli|api|spec|dashboard|board)",
    re.IGNORECASE,
)
ACCEPTANCE_RE = re.compile(
    r"(?:验收|通过|测试|验证|覆盖|至少|不超过|小于|大于|格式|字段|输出为|返回|assert|test|verify|done when|criteria|under \d+|<=|>=)",
    re.IGNORECASE,
)
CONSTRAINT_RE = re.compile(
    r"(?:约束|限制|不要|禁止|仅限|本地|脱敏|兼容|保留|依赖|python|node|react|sqlite|macos|linux|budget|deadline|only|never|must not|do not|local-only)",
    re.IGNORECASE,
)
HEDGING_RE = re.compile(
    r"(?:大概|随便|差不多|看看吧|搞一个|弄一下|优化一下|改好一点|something like|kind of|maybe a|or whatever|make it better)",
    re.IGNORECASE,
)
FISHING_RE = re.compile(
    r"(?:你怎么看|有啥想法|行不行|thoughts\?|what do you think\?|any ideas\?)",
    re.IGNORECASE,
)
PADDING_RE = re.compile(
    r"(?:你是一位拥有\d+年|世界顶级|资深专家|act as a world-class|you are an expert with \d+ years)",
    re.IGNORECASE,
)
COMPLEX_BUILD_RE = re.compile(
    r"(?:系统|平台|看板|插件|架构|工作流|全栈|开源项目|dashboard|kanban|plugin|architecture|platform|workflow)",
    re.IGNORECASE,
)
BUG_RE = re.compile(
    r"(?:报错|失败|崩了|不行|bug|error|exception|traceback|crash)",
    re.IGNORECASE,
)
REPRO_RE = re.compile(
    r"(?:复现|命令|步骤|期望|实际|堆栈|日志|expected|actual|repro|command|stack)",
    re.IGNORECASE,
)


def load_pattern_map() -> dict[int, dict]:
    data = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    mapping: dict[int, dict] = {}
    for family in data.get("families", []):
        for pattern in family.get("patterns", []):
            mapping[pattern["id"]] = {
                "id": pattern["id"],
                "name": pattern["name"],
                "family": family["family"],
                "fix": pattern["fix"],
            }
    return mapping


def audit_prompt(text: str) -> dict:
    raw = text.strip()
    patterns = load_pattern_map()
    flagged_ids: list[int] = []

    if not DELIVERABLE_RE.search(raw):
        flagged_ids.append(1)
    if not ACCEPTANCE_RE.search(raw):
        flagged_ids.append(4)
    if HEDGING_RE.search(raw):
        flagged_ids.append(5)
        if re.search(r"(?:优化一下|改好一点|make it better)", raw, re.IGNORECASE):
            flagged_ids.append(6)
    if not CONSTRAINT_RE.search(raw) and len(raw) < 160:
        flagged_ids.append(8)
    if FISHING_RE.search(raw):
        flagged_ids.append(16)
    if PADDING_RE.search(raw):
        flagged_ids.append(21)
    if BUG_RE.search(raw) and not REPRO_RE.search(raw):
        flagged_ids.append(23)

    multi_clauses = len(re.findall(r"(?:顺便|另外|还有|并且|以及|and also|\n\s*[-*0-9]+[.、)])", raw, re.IGNORECASE))
    if multi_clauses >= 2 and not re.search(r"(?:先.*再|顺序|步骤|第一|1[.、])", raw):
        flagged_ids.append(13)

    is_complex = bool(COMPLEX_BUILD_RE.search(raw)) or multi_clauses >= 2 or len(raw) >= 180
    recommended_mode = "Brainstorm Spec" if is_complex and len(flagged_ids) >= 2 else "Quick Refine"

    unique_ids = list(dict.fromkeys(flagged_ids))
    flagged = [patterns[i] for i in unique_ids if i in patterns]
    score = max(0, 100 - len(flagged) * 14)

    return {
        "raw_length": len(raw),
        "clarity_score": score,
        "recommended_mode": recommended_mode,
        "flagged_count": len(flagged),
        "flagged": flagged,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit a raw prompt against prompt-craft anti-patterns.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", help="Prompt text to audit")
    group.add_argument("--file", type=Path, help="Read prompt text from a file")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args(argv)

    raw_text = args.text if args.text is not None else args.file.read_text(encoding="utf-8")
    report = audit_prompt(raw_text)

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    print(f"Clarity score : {report['clarity_score']}/100")
    print(f"Recommended   : {report['recommended_mode']}")
    if not report["flagged"]:
        print("Flagged issues: none")
        return 0
    print("Flagged issues:")
    for item in report["flagged"]:
        print(f"  - #{item['id']} {item['name']}: {item['fix']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
