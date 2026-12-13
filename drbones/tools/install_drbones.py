#!/usr/bin/env python3
"""Install a committed Doctor Bones snapshot in a host project's drbones/."""
from __future__ import annotations

import argparse
import io
import shutil
import stat
import subprocess
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

SOURCE = Path(__file__).resolve().parents[1]


def install_snapshot(project: Path, snapshot: bytes) -> Path:
    project = project.resolve()
    if not project.is_dir():
        raise ValueError("The host project directory must already exist.")
    target = project / "drbones"
    if target.exists() or target.is_symlink():
        raise FileExistsError(f"Refusing to replace existing {target}")
    with tempfile.TemporaryDirectory(prefix=".drbones-install-", dir=project) as tmp:
        stage = Path(tmp) / "drbones"
        stage.mkdir()
        with zipfile.ZipFile(io.BytesIO(snapshot)) as archive:
            for item in archive.infolist():
                relative = PurePosixPath(item.filename)
                if relative.is_absolute() or ".." in relative.parts or "\\" in item.filename:
                    raise ValueError(f"Unsafe snapshot path: {item.filename}")
                if not relative.parts or item.is_dir():
                    continue
                if any(part in {".git", ""} or ":" in part for part in relative.parts):
                    raise ValueError(f"Unsafe snapshot path: {item.filename}")
                if stat.S_ISLNK(item.external_attr >> 16):
                    raise ValueError(f"Unexpected symlink: {item.filename}")
                if relative.parts[0] == "workorders" and relative.as_posix() not in {
                    "workorders/README.md", "workorders/TEMPLATE.md"
                }:
                    continue
                output = stage.joinpath(*relative.parts)
                output.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(item) as src, output.open("xb") as dst:
                    shutil.copyfileobj(src, dst)
        for required in ("AGENTS.md", "README.md", "tools/pmp_check.py",
                         "schemas/workorder-contract.json", "workorders/TEMPLATE.md"):
            if not (stage / required).is_file():
                raise ValueError(f"Snapshot missing {required}")
        if target.exists() or target.is_symlink():
            raise FileExistsError(f"Refusing to replace existing {target}")
        stage.rename(target)
    return target


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Existing host project directory")
    args = parser.parse_args()
    try:
        prefix = subprocess.check_output(
            ["git", "-C", str(SOURCE), "rev-parse", "--show-prefix"], text=True
        ).strip().rstrip("/")
        tree = f"HEAD:{prefix}" if prefix else "HEAD"
        snapshot = subprocess.check_output(
            ["git", "-C", str(SOURCE), "archive", "--format=zip", tree]
        )
        target = install_snapshot(args.project, snapshot)
    except (OSError, ValueError, zipfile.BadZipFile, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Doctor Bones installation failed: {exc}\n")
    print(f"Installed {target}")
    print("Point your AI at drbones/AGENTS.md and the host project's own guidance.")
    print("Optional: add a link to drbones/AGENTS.md in the host's AGENTS.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
