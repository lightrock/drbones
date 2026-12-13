For the public introduction, see the [Doctor Bones GitHub Pages site](https://lightrock.github.io/drbones/).

# Doctor Bones

Doctor Bones is a vendor-independent, repository-native discipline layer for AI-assisted development, installed in a project's `drbones/` subfolder.

It helps you keep project memory inside the repo instead of trapped in chat. It gives your human/AI team a shared operating discipline: workorders, playbooks, examples, checks, handoff rules, and release-readiness habits.

Start with your own project and add Doctor Bones inside it, rather than making Doctor Bones the project root.

You do not necessarily have to fetch your copy of this template to your local PC or agent environment to use it. Doctor Bones carries its cognitive architecture in the repository itself. If you follow the startup instructions below, your foreground AI should have enough project smarts to reason from the repo guidance, examples, playbooks, checks, and handoff rules.

By default, nothing has to "run" anywhere in the traditional way, and you do not necessarily have to invoke an executor such as Codex. Point your foreground AI at the appropriate Doctor Bones-based repository instance first. Use an executor only when the task needs file edits, a runtime environment, checks, commits, or pull requests.

## More about the idea 

Before the AI codes, teach the repo how to talk. Before the AI claims done, define what done means. Before the AI recommends, separate evidence from conclusion. Before the AI patches, define authority, verification, and boundary rules.

Can we define the repo-native standards that Cursor, Codex, Claude Code, Copilot... and GitHub bots should obey?

Can we make it easy to tailor for your specific needs?

## Working on it / TODO / TO FINISH

See [TODO.md](TODO.md) for the rough working list of what still needs to become repo files, schemas, rubrics, examples, checks, and integration targets.

## Languages

- English: this file
- [Español](docs/i18n/README.es.md)
- [Français](docs/i18n/README.fr.md)
- [Deutsch](docs/i18n/README.de.md)
- [Português do Brasil](docs/i18n/README.pt-BR.md)
- [हिन्दी](docs/i18n/README.hi.md)

## What this is

It is a repo-native discipline layer for using AI assistants and coding agents without losing intent, constraints, checks, or project history.

The basic model is:

```text
human intent
→ foreground AI clarifies the task
→ repo captures durable guidance
→ executor AI performs bounded work
→ checks verify what can be verified
→ completion ties back to source intent
```

Think of the foreground AI as the planning and architecture assistant. Think of the executor AI as the worker with file access, a runtime environment, tests, and commit/PR tools.

The repo is the memory and discipline layer between them.

## Getting started

On the [upstream repository](https://github.com/lightrock/drbones), click **Use this template → Create a new repository**. The new repository already contains `drbones/`, a small root README and an AI discovery pointer. No installer is needed. For an existing project, use the optional installer. Your project owns its README, source layout and CI.

See [installation instructions](docs/install-in-project.md) for the installer, optional root AI discovery link and upgrade boundary.

1. Read the host project's own README and instructions.
2. Read `drbones/AGENTS.md`, `drbones/readme_pmp.md` and `drbones/examples/README.md`.
3. Use workorders for substantial work and run the relevant checks.

## Process boundary

Use `lightrock/drbones` only for Doctor Bones upstream development. Project-specific workorders, lessons and memory belong in the host repository's `drbones/` directory. Legacy root-layout installations remain supported; the upstream source now uses the same nested layout as new projects.

## Foreground AI startup prompt

```text
You are the foreground AI for <your project repository URL>.

Current repo state beats chat memory. Inspect the host repository and its own guidance.
Read drbones/AGENTS.md, drbones/readme_pmp.md, drbones/examples/README.md
and relevant routed guidance before planning work. Identify the current state,
target, constraints, foreground/executor decision, and smallest useful next move.
Create project workorders in drbones/workorders/, not in the upstream repository.
```

## Workorder shortcut

For substantial work in your host project repository, talk with the foreground AI until the task is clear, then say:

```text
Create a workorder and also show it to me here.
```

You can copy a link to the workorder file under drbones/workorders/ and tell your executor AI, working in an environment for your project repository, to perform it.

You can also copy/paste the workorder body if you asked the foreground AI to show it first. Keep that copy/paste block clean: no citations, assistant notes, explanations, extra links, or commentary inside the workorder body.

## Checks

From a host project root, run:

```text
python drbones/tools/pmp_check.py --area all
python -m pytest drbones/tests
```

For legacy root-layout installations, omit the `drbones/` prefix and use `python -m pytest tests`.

If a check fails, paste the exact command output into the foreground AI and ask for the smallest safe fix.
