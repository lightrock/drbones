from __future__ import annotations

import importlib.util
import io
import zipfile
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "install_drbones", Path(__file__).resolve().parents[1] / "tools/install_drbones.py"
)
installer = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(installer)


def snapshot(extra=None):
    entries = {
        "README.md": "workorder",
        "AGENTS.md": "workorder",
        "tools/pmp_check.py": "",
        "schemas/workorder-contract.json": "{}",
        "workorders/README.md": "",
        "workorders/TEMPLATE.md": "",
        "workorders/old-source-task.md": "upstream history",
        ".github/workflows/checks.yml": "reference only",
    }
    entries.update(extra or {})
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w") as archive:
        for name, value in entries.items():
            archive.writestr(name, value)
    return output.getvalue()


def test_install_preserves_host_and_excludes_upstream_workorders(tmp_path):
    (tmp_path / "README.md").write_text("host")
    (tmp_path / "AGENTS.md").write_text("host rules")
    (tmp_path / "src").mkdir()
    target = installer.install_snapshot(tmp_path, snapshot())
    assert target == tmp_path / "drbones"
    assert {p.name for p in tmp_path.iterdir()} == {"README.md", "AGENTS.md", "src", "drbones"}
    assert (tmp_path / "README.md").read_text() == "host"
    assert (tmp_path / "AGENTS.md").read_text() == "host rules"
    assert (target / "workorders/TEMPLATE.md").exists()
    assert not (target / "workorders/old-source-task.md").exists()
    assert (target / ".github/workflows/checks.yml").exists()
    assert not (tmp_path / ".github").exists()
    with pytest.raises(FileExistsError):
        installer.install_snapshot(tmp_path, snapshot())


def test_unsafe_snapshot_does_not_leave_partial_install(tmp_path):
    with pytest.raises(ValueError):
        installer.install_snapshot(tmp_path, snapshot({"../outside": "unsafe"}))
    assert not list(tmp_path.iterdir())


def test_missing_required_file_does_not_leave_partial_install(tmp_path):
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w") as archive:
        archive.writestr("README.md", "partial")
    with pytest.raises(ValueError):
        installer.install_snapshot(tmp_path, output.getvalue())
    assert not list(tmp_path.iterdir())
