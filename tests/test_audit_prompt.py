import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import audit_prompt  # noqa: E402


class AuditPromptTest(unittest.TestCase):
    def test_vague_prompt_flags_core_defects(self):
        report = audit_prompt.audit_prompt("帮我优化一下这个项目，大概弄好看一点，你怎么看？")
        ids = {item["id"] for item in report["flagged"]}
        self.assertIn(1, ids)
        self.assertIn(4, ids)
        self.assertIn(5, ids)
        self.assertIn(6, ids)
        self.assertIn(16, ids)
        self.assertLess(report["clarity_score"], 60)

    def test_complex_underspecified_routes_to_brainstorm(self):
        report = audit_prompt.audit_prompt(
            "帮我做一个多群微信看板系统，顺便加上插件配置，还有自动追踪和提醒功能"
        )
        self.assertEqual(report["recommended_mode"], "Brainstorm Spec")

    def test_sharp_prompt_scores_high(self):
        sharp = (
            "修改 scripts/audit_prompt.py 脚本，补充 JSON 输出字段。"
            "约束：只用 Python 标准库，仅限本地运行，不要修改现有测试夹具。"
            "验收标准：运行 python3 -m unittest 全部通过。"
        )
        report = audit_prompt.audit_prompt(sharp)
        self.assertEqual(report["recommended_mode"], "Quick Refine")
        self.assertGreaterEqual(report["clarity_score"], 85)

    def test_cli_json_output(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts/audit_prompt.py"), "--text", "报错了帮我看下", "--json"],
            capture_output=True,
            text=True,
            check=True,
        )
        payload = json.loads(proc.stdout)
        ids = {item["id"] for item in payload["flagged"]}
        self.assertIn(23, ids)


if __name__ == "__main__":
    unittest.main()
