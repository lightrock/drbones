import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("intake", Path(__file__).resolve().parents[1] / "tools/sync_workorder_issues.py")
intake = importlib.util.module_from_spec(spec)
spec.loader.exec_module(intake)

A = "drbones/workorders/2026-12-13-0400-by-user-carry.md"
B = "drbones/workorders/2026-12-13-0401-by-user-product.md"


def test_retry_and_closed_issue_do_not_duplicate():
    issues = [{"body": f"<!-- drbones-workorder: {A} -->", "state": "closed"}]
    def create(payload):
        issues.append(payload)
        return {"number": 42}
    assert intake.sync([A, B, B], issues, create, "owner/repo", "abc", "https://github.com") == [42]
    assert intake.sync([A, B], issues, create, "owner/repo", "def", "https://github.com") == []
    assert "/blob/abc/" + B in issues[-1]["body"]


def test_pull_requests_are_not_issue_records():
    assert intake.issue_markers([{"body": f"<!-- drbones-workorder: {A} -->", "pull_request": {}}]) == set()


def test_only_permanent_workorders_are_registered(tmp_path):
    (tmp_path / "schemas").mkdir()
    (tmp_path / "schemas/workorder-contract.json").write_bytes(
        (intake.ROOT / "schemas/workorder-contract.json").read_bytes())
    (tmp_path / "workorders").mkdir()
    for name in [Path(A).name, "README.md", "TEMPLATE.md", "latest.md", "random.md"]:
        (tmp_path / "workorders" / name).write_text("example")
    assert intake.workorder_paths(tmp_path) == [A]


def test_issue_text_distinguishes_registration_from_assignment():
    result = intake.issue_payload(A, "owner/repo", "abc", "https://github.com")
    assert "queued for lead review" in result["body"]
    assert "not authorization to execute" in result["body"]
    assert intake.issue_markers([result]) == {A}
