import os
import subprocess
import textwrap
from pathlib import Path


def test_gitflow_guard_validates_pr_sources() -> None:
    workflow = (Path(__file__).resolve().parents[1] / ".github" / "workflows" / "gitflow-guard.yml").read_text()
    assert "\n  pull_request_target:\n" in workflow
    assert "actions/checkout@" not in workflow
    marker = "        run: |\n"
    assert workflow.count(marker) == 1
    script = textwrap.dedent(workflow.split(marker, 1)[1])
    cases = (
        ("develop", "codex/setup-environment", "example/project", 0),
        ("develop", "feature/example", "other/project", 0),
        ("develop", "feat/example", "example/project", 1),
        ("develop", "unscoped", "example/project", 1),
        ("main", "develop", "example/project", 0),
        ("main", "hotfix/security", "example/project", 0),
        ("main", "develop", "other/project", 1),
        ("main", "hotfix/security", "other/project", 1),
        ("main", "develop", "", 1),
        ("main", "codex/setup-environment", "example/project", 1),
        ("", "main", "example/project", 1),
    )
    for base, head, source, expected in cases:
        env = os.environ | {
            "GITHUB_BASE_REF": base,
            "GITHUB_HEAD_REF": head,
            "HEAD_REPOSITORY": source,
            "GITHUB_REPOSITORY": "example/project",
        }
        result = subprocess.run(["bash", "-c", script], env=env, capture_output=True, text=True)
        assert result.returncode == expected, (base, head, source, result.stdout, result.stderr)
