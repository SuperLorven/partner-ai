from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class CollaborationFoundationTests(unittest.TestCase):
    def read(self, relative_path: str) -> str:
        return (ROOT / relative_path).read_text(encoding="utf-8")

    def test_required_files_and_directories_exist(self) -> None:
        required_files = (
            "RULES.md",
            "STATE.md",
            "AGENTS.md",
            "CLAUDE.md",
            "GEMINI.md",
            ".gitignore",
            "tasks/_模板.md",
            "tasks/001-collaboration-foundation.md",
            "decisions/0001-use-git-for-collaboration.md",
        )
        for relative_path in required_files:
            with self.subTest(path=relative_path):
                self.assertTrue((ROOT / relative_path).is_file())

        for relative_path in ("decisions", "tasks"):
            with self.subTest(directory=relative_path):
                self.assertTrue((ROOT / relative_path).is_dir())

    def test_entry_files_are_identical_and_linked(self) -> None:
        entry_names = ("AGENTS.md", "CLAUDE.md", "GEMINI.md")
        contents = {name: self.read(name) for name in entry_names}
        self.assertEqual(len(set(contents.values())), 1)

        for name, content in contents.items():
            with self.subTest(entry=name):
                self.assertIn("RULES.md", content)
                self.assertIn("STATE.md", content)
                self.assertIn("tasks/", content)
                self.assertIn("没读完之前不要动手", content)

    def test_task_template_contains_workflow_sections(self) -> None:
        template = self.read("tasks/_模板.md")
        required_sections = (
            "## 目标",
            "## 怎么算做完",
            "## 开发记录（开发 AI 填）",
            "## 审计意见（审计 AI 填，只读，不改代码）",
            "## 发现（范围外的问题，先记着）",
        )
        for section in required_sections:
            with self.subTest(section=section):
                self.assertIn(section, template)

    def test_current_task_has_testable_acceptance_criteria(self) -> None:
        task = self.read("tasks/001-collaboration-foundation.md")
        self.assertIn("## 目标", task)
        self.assertIn("## 怎么算做完", task)
        self.assertIn("python -m unittest discover -s tests -v", task)
        checkbox_count = sum(task.count(mark) for mark in ("- [ ]", "- [x]"))
        self.assertGreaterEqual(checkbox_count, 5)

    def test_rules_cover_scope_secrets_verification_and_audit(self) -> None:
        rules = self.read("RULES.md")
        for required_text in ("只做当前任务", "原始数据只读", "密码、密钥、令牌", "没验证", "审计 AI"):
            with self.subTest(rule=required_text):
                self.assertIn(required_text, rules)

    def test_gitignore_protects_local_state_and_secrets(self) -> None:
        patterns = {
            line.strip()
            for line in self.read(".gitignore").splitlines()
            if line.strip() and not line.startswith("#")
        }
        for required_pattern in (
            ".obsidian/workspace.json",
            ".obsidian/workspace-mobile.json",
            ".env",
            ".env.*",
            "!.env.example",
            "*.key",
            "*.pem",
            "secrets.json",
            "credentials.json",
        ):
            with self.subTest(pattern=required_pattern):
                self.assertIn(required_pattern, patterns)


if __name__ == "__main__":
    unittest.main()
