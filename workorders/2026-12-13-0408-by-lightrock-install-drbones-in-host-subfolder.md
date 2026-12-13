# Install Doctor Bones as a host project subfolder

## Purpose
Keep new projects clean and independent of the Doctor Bones upstream layout.

## Scope
Provide a default drbones/ installation path, update discovery and boundary guidance, and keep the existing standalone source usable.

## Files/areas likely to change
Installer, tests, root guidance, installation documentation, translated README notices, public site, checker root resolution.

## Out of scope
Existing host migrations, automatic upgrades, activation of host CI, unrelated upstream content.

## Constraints
No overwrite of host files or existing installation; no upstream workorder history in new projects; no nested Git checkout. Preserve source website and legacy compatibility.

## Required checks
Run python tools/pmp_check.py --area all and python -m pytest. Install into a new host fixture and verify the nested checker and tests, no host changes, and refusal on existing destination.

## Expected result
A host project has a drbones/ directory and retains its own root.

## Fallback behavior
Report any blocked check or incompatible assumption; do not assert verification without evidence.

## Lessons learned
Record any recurring installation or path-resolution trap discovered during verification.

## Completion note
Report changed files, checks run, checks passed or failed, checks not run and why, lessons learned created or not needed, open questions, and exact workorder path.
