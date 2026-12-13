# Install Doctor Bones inside a project

The host repository owns its name, README, source code, tests, documentation, CI and project-specific rules. Doctor Bones is a subordinate discipline and memory layer, not the project's skeleton.

## New GitHub projects (default)

Open [lightrock/drbones](https://github.com/lightrock/drbones), select **Use this template**, then **Create a new repository**. The default branch already contains the nested `drbones/` directory. No clone, installer, or manual move is needed. The root README is a placeholder for your own project and the root AGENTS.md is only a discovery link. The root GitHub Actions workflow is a small adapter; replace or remove it if your project does not need it. The Doctor Bones license applies to Doctor Bones, not automatically to host project files.

## Existing projects (optional installer)

Create or choose your own project directory first. Clone Doctor Bones into a separate temporary or tools directory, not inside the host. From its checkout, run:

```sh
git clone https://github.com/lightrock/drbones.git
python drbones/drbones/tools/install_drbones.py /path/to/my-project
```

The installer copies the committed upstream snapshot to the host's `drbones/`. It does not create nested Git history, import upstream workorders, modify existing host files, or activate upstream GitHub workflows. It refuses to replace an existing installation. Commit the resulting folder in the host repository so project memory is durable.

```text
my-project/
  README.md
  AGENTS.md             # optional host-owned AI entry point
  src/                  # whatever the host actually needs
  drbones/
    AGENTS.md
    readme_pmp.md
    docs/
    examples/
    workorders/
    playbooks/
    lessons-learned/
    schemas/
    rubrics/
    tools/
    tests/
```

All Doctor Bones paths are relative to its own directory unless explicitly identified as host paths. Project workorders live in `drbones/workorders/` but may name authorized changes anywhere in the host repository. The upstream `lightrock/drbones` is not the host when developing a separate project.

For agents that automatically discover only root-level guidance, optionally add this line to the host's own AGENTS.md (do not overwrite existing instructions):

> Read drbones/AGENTS.md and its relevant routed guidance before planning or executing project work. Host-specific instructions and human authority remain in force.

Foreground startup: identify the host repository, read its README and applicable instructions, then read `drbones/AGENTS.md`, `drbones/readme_pmp.md`, and relevant examples and doctrine. In a legacy root-layout installation, those same Doctor Bones paths have no prefix.

From the host root, run:

```sh
python drbones/tools/pmp_check.py --area all
python -m pytest drbones/tests
```

Run host-specific tests separately. The nested `.github/` files are reference material only; GitHub does not activate workflows or PR templates from that location. A host may explicitly integrate the checks into its own CI, without replacing host workflows.

Upgrades must reconcile upstream changes with local workorders, lessons, doctrine and other project memory; do not replace the folder blindly. This installer is for initial installation only.

## Workorder issue automation

New template repositories include the active root `.github/workflows/workorder-issues.yml`. Enable GitHub Issues and Actions in the host repository. For existing-project installations, copy the reference workflow from `drbones/.github/workflows/workorder-issues.yml` into the host's root `.github/workflows/` after review. It requests only contents read and issues write. See [workorder intake](workorder-intake.md) for its default-branch and manual backfill behavior.
