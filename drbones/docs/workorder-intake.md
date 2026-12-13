# Workorder intake and merge by intent

## Registration is not execution

A dated workorder records a proposed task, purpose, constraints, and acceptance evidence. Checking it into the host repository's default branch registers it for review. It does not itself authorize an executor to implement it. Explicit human assignments or assignments by a lead AI within delegated human authority remain valid.

GitHub Issues are the searchable intake and coordination index. The committed workorder is the durable contract; an issue description, comment, label, or issue closure is not a replacement for that contract or proof of implementation.

## Automatic issue registration

The root workflow runs when workorders are pushed or merged into the default branch, and can be run manually for backfill. It scans the current default-branch workorder directory, validates permanent filenames against the contract, and creates one issue per path when no corresponding issue exists. It includes a link to the observed immutable commit and a stable path marker. The same path retains the same issue across edits, retries, and closed issues. Do not rename permanent workorder files or copy their marker to other issues.

README.md, TEMPLATE.md, reserved rolling names, and non-workorder files are not registered. Unmerged branch workorders are not registered automatically; they can be reviewed in their pull request. This avoids publishing issues from untrusted branches or duplicate proposals. No issue is closed, reopened, assigned, or interpreted as an instruction by the registration automation.

The workflow needs Issues enabled, Actions enabled, and issues: write permission for its token. If unavailable, report the failed run and register or backfill after permissions are restored. The host can run the workflow manually after adopting DrBones.

## Lead AI batch review

The designated lead AI periodically, or when requested by the human, reviews queued workorders together with current repository state and relevant issue history. A batch may contain workorders from multiple humans, AIs, or vendors.

1. Read each canonical workorder, its recorded purpose, constraints, expected result, required checks, issue, and current revision. Separate the intended outcome from the proposed implementation.
2. Identify duplicate outcomes, dependencies, shared architectural opportunities, contradictory requirements, already satisfied intent, and obsolete assumptions.
3. Choose a disposition for each source: independent, consolidate, sequence/defer, already satisfied with evidence, or recommend rejection with rationale. Distinguish a rejected method from a rejected intent.
4. If a better shared implementation exists, create a new permanent dated consolidation workorder. Record each source path, revision and issue number, intended outcome, preserved constraints and required checks, differences in approach, dependencies, and reason for the disposition. Keep original source files unchanged as historical records.
5. Within explicit delegated authority, authorize the reconciled plan; otherwise present it for human approval. Material changes to requested outcomes, conflicting constraints, scope expansion beyond authority, and rejected human requirements need human decisions.
6. Link the consolidation workorder and its issue from the source issues, and record their queued/superseded-by/deferred status in comments. Avoid closing issues merely because their proposed approach was replaced. Close only after verified satisfaction or an authorized rejection/cancellation, with a reason and a link to the evidence or decision.
7. Assign executors the authorized consolidated workorder, not all conflicting original approaches. Completion must trace back to every source intent, including unsatisfied or deferred requirements.

## Example

Three contributors propose separate changes to carry handling, arithmetic navigation, and product observations. The lead finds a shared transfer provider would address all three. Instead of commissioning three competing implementations, it records a consolidated provider workorder, maps every original acceptance condition, retains the original contracts, and links all four issues. An executor implements the consolidated plan. The original issues are resolved only when their respective acceptance conditions are verified or an authorized disposition is recorded.

Merge by intent is not permission to erase, rewrite, or ignore human intent. It is permission to find a more coherent implementation of compatible intent within the authority granted.
