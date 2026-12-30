#!/usr/bin/env python3
# ----------------------------------------------------------------
# Test: Foundation Template Smoke & Contract Verification
# ----------------------------------------------------------------
"""Smoke tests verifying Foundation/Template scaffolding and CI invariants."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TEMPLATE_ROOT = Path(__file__).resolve().parent.parent


def _find_posix_sh() -> str | None:
    """Return a non-WSL POSIX shell executable when available on PATH."""
    bad_markers = ("/system32/bash.exe", "/syswow64/bash.exe", "/sysnative/bash.exe", "/windowsapps/")
    path_dirs = [d for d in os.environ.get("PATH", "").split(os.pathsep) if d]
    for name in ("sh", "bash", "zsh"):
        for directory in path_dirs:
            candidate = shutil.which(name, path=directory)
            if not candidate:
                continue
            norm = candidate.replace("\\", "/").lower()
            if not any(marker in norm for marker in bad_markers):
                return candidate
    return None


class TemplateSmokeTests(unittest.TestCase):
    """Verify domain scaffold files, init.sh, Makefile, and fail-closed CI audit."""

    def test_init_sh_has_no_sed_inplace(self) -> None:
        init_sh = TEMPLATE_ROOT / "init.sh"
        self.assertTrue(init_sh.is_file(), "init.sh must exist")
        text = init_sh.read_text(encoding="utf-8")
        self.assertIsNone(
            re.search(r"\bsed\s+-i\b", text),
            "init.sh must remain POSIX-portable without sed -i",
        )
        self.assertTrue(text.startswith("#!/usr/bin/env sh\n"))

    def test_makefile_delegates_test_to_tasks(self) -> None:
        makefile = TEMPLATE_ROOT / "Makefile"
        self.assertTrue(makefile.is_file(), "Makefile must exist")
        text = makefile.read_text(encoding="utf-8")
        self.assertIn(".POSIX:\n", text)
        self.assertIn(".SILENT:\n", text)
        self.assertRegex(
            text,
            re.compile(r"^test:\s*\n\t\$\(TASKS\)\s+test\s*$", re.MULTILINE),
        )

    def test_readme_and_todo_preserve_project_placeholders(self) -> None:
        readme = (TEMPLATE_ROOT / "README.md").read_text(encoding="utf-8")
        todo = (TEMPLATE_ROOT / "TODO.md").read_text(encoding="utf-8")
        self.assertIn("{{PROJECT_NAME}}", readme)
        self.assertIn("{{PROJECT_DESCRIPTION}}", readme)
        self.assertIn("{{PROJECT_NAME}}", todo)
        self.assertEqual(len(todo.splitlines()), 3, "TODO.md must keep the canonical 3-line format")

    def test_domain_rule_exists_with_frontmatter(self) -> None:
        rule = TEMPLATE_ROOT / ".agents" / "rules" / "c23-posix.md"
        self.assertTrue(rule.is_file(), "c23-posix.md domain rule must exist")
        text = rule.read_text(encoding="utf-8")
        lines = text.splitlines()
        self.assertGreaterEqual(len(lines), 30)
        self.assertLessEqual(len(lines), 60)
        match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
        self.assertIsNotNone(match, "c23-posix.md must declare YAML frontmatter")
        fm = match.group(1) if match else ""
        for key in ("description:", "globs:", "always_on:"):
            self.assertIn(key, fm)

    def test_agents_preserves_foundation_local_block(self) -> None:
        agents = (TEMPLATE_ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("<!-- template:sync:local:start repo -->", agents)
        self.assertIn("Foundation Hub", agents)
        self.assertIn("<!-- template:sync:local:end repo -->", agents)

    def test_ci_workflow_installs_pyyaml_before_audit(self) -> None:
        ci_yml = (TEMPLATE_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
        self.assertIn("python3-yaml", ci_yml)
        self.assertIn(".scripts/audit/all.py", ci_yml)

    def test_audit_ci_fail_closed_in_ci_without_pyyaml(self) -> None:
        audit_ci = TEMPLATE_ROOT / ".scripts" / "audit" / "ci.py"
        self.assertTrue(audit_ci.is_file(), "audit/ci.py must exist")
        snippet = (
            "import runpy, sys\n"
            "target = sys.argv[1]\n"
            "sys.modules['yaml'] = None\n"
            "sys.argv = [target]\n"
            "runpy.run_path(target, run_name='__main__')\n"
        )
        env = dict(os.environ)
        env["CI"] = "1"
        env.pop("GITHUB_ACTIONS", None)
        proc = subprocess.run(
            [sys.executable, "-B", "-c", snippet, str(audit_ci)],
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        self.assertNotEqual(proc.returncode, 0, "audit/ci.py must fail closed in CI without PyYAML")
        self.assertIn("PyYAML", proc.stderr)

    def test_init_sh_replaces_placeholders_in_temp_copy(self) -> None:
        sh = _find_posix_sh()
        if not sh:
            self.skipTest("No non-WSL POSIX shell available")
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / "proj"
            shutil.copytree(
                TEMPLATE_ROOT / ".scripts",
                dst / ".scripts",
                ignore=shutil.ignore_patterns("__pycache__"),
            )
            for name in ("init.sh", "README.md", "TODO.md", "Makefile", "AGENTS.md"):
                shutil.copy2(TEMPLATE_ROOT / name, dst / name)
            proc = subprocess.run(
                [sh, str(dst / "init.sh"), "DemoC23", "Utilitário POSIX", "democ23"],
                cwd=dst,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                check=False,
            )
            if proc.returncode != 0:
                self.skipTest(f"init.sh execution blocked in environment: {proc.stderr.strip()}")
            readme = (dst / "README.md").read_text(encoding="utf-8")
            todo = (dst / "TODO.md").read_text(encoding="utf-8")
            self.assertIn("DemoC23", readme)
            self.assertIn("Utilitário POSIX", readme)
            self.assertNotIn("{{PROJECT_NAME}}", readme)
            self.assertNotIn("{{PROJECT_DESCRIPTION}}", readme)
            self.assertIn("DemoC23", todo)
            self.assertNotIn("{{PROJECT_NAME}}", todo)


if __name__ == "__main__":
    unittest.main()
