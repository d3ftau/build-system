"""Hook scripts fed real tool-input JSON. Run: python3 -m unittest discover tests"""

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

HOOKS = Path(__file__).resolve().parent.parent / "hooks"


def run_hook(name, tool_input, tool="Bash"):
    payload = json.dumps({"tool_name": tool, "tool_input": tool_input, "cwd": "/nonexistent"})
    return subprocess.run(["bash", str(HOOKS / name)], input=payload, capture_output=True, text=True).returncode


class KnownFailingChecksTest(unittest.TestCase):
    def test_bash_write_to_allowlist_is_blocked(self):
        for cmd in [
            "echo AssertionError >> .claude/known-failing-checks",
            "sed -i 's/x/y/' proj/.claude/known-failing-checks",
            "printf 'Error\\n' | tee -a .claude/known-failing-checks",
        ]:
            self.assertEqual(run_hook("git-guard.sh", {"command": cmd}), 2, cmd)

    def test_unrelated_bash_is_allowed(self):
        self.assertEqual(run_hook("git-guard.sh", {"command": "make check"}), 0)

    def test_edit_to_allowlist_still_blocked(self):
        self.assertEqual(run_hook("no-skipped-tests.sh", {"file_path": "/p/.claude/known-failing-checks", "content": "x"}, "Write"), 2)


class VerifyBeforeStopTest(unittest.TestCase):
    def gate(self, *commands):
        """Exit code after these slash commands and an edit, in a project whose check fails."""
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "Makefile").write_text("check:\n\t@exit 1\n")
            user = [{"type": "user", "message": {"content": f"<command-name>/{c}</command-name>"}} for c in commands]
            edit = {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Edit"}]}}
            transcript = Path(d) / "t.jsonl"
            transcript.write_text("\n".join(json.dumps(e) for e in [*user, edit]))
            payload = json.dumps({"cwd": d, "transcript_path": str(transcript)})
            return subprocess.run(
                ["bash", str(HOOKS / "verify-before-stop.sh")], input=payload, capture_output=True, text=True
            ).returncode

    def test_guide_during_a_build_keeps_the_gate_on(self):
        self.assertEqual(self.gate("build"), 2)
        self.assertEqual(self.gate("build", "guide"), 2)

    def test_gate_is_off_outside_a_build(self):
        self.assertEqual(self.gate("guide"), 0)
        self.assertEqual(self.gate("build", "checkpoint"), 0)


if __name__ == "__main__":
    unittest.main()
