# Contributing and Maintenance Guide

This guide describes how to maintain this skill library. It covers the
verification protocol every change must pass, the external sources to
monitor over time, and the release and cross-repository coordination
rules.

## Repository layout

Each top-level directory is one skill following the
[Agent Skills](https://agentskills.io/specification) format:

```
<skill-name>/
├── SKILL.md          # required: YAML frontmatter + instructions
└── references/       # optional: on-demand reference material
```

`vibe-skill-validator` (in this library) is the reference implementation
of the quality bar: every skill here is expected to pass its own
checklist.

## Skill standard

Frontmatter (per the Agent Skills specification and Vibe's schema):

- `name` (required): `^[a-z0-9]+(-[a-z0-9]+)*$`, 1-64 chars, must match
  the directory name.
- `description` (required): 1-1024 chars; state what the skill does and
  when to load it. Recommended: `USE FOR:` / `DO NOT USE FOR:` phrases.
- `user-invocable` (optional, Vibe extension, default `true`).
- `allowed-tools` (optional, experimental): a **single space-separated
  string** (e.g. `allowed-tools: read_file grep bash`). YAML list form
  (`- item` entries) does not match the specification.
- `license`, `compatibility`, `metadata` (optional).
- No other (undefined) keys.

Body structure (recommended section order, enforced by the validator
for skills that perform irreversible or external operations):

1. `## Target Audience`
2. `## Scope and Boundaries` (state whether source code is edited)
3. `## User Confirmation` (classify read-only vs. irreversible ops)
4. `## Prerequisites`
5. Workflow / instructions
6. `## When to Re-run` (if applicable)

Keep `SKILL.md` under 500 lines; move detail into `references/`.
Reference files one level deep from `SKILL.md`.

## Naming and distribution policy

- Skills are distributed with bare, descriptive names, matching the Agent
  Skills convention and reference ecosystems such as anthropics/skills.
  Attribution comes from the repository, not from skill names. Do not add
  vendor prefixes (`org-skill-name`); short names keep `/skill-name`
  invocation usable.
- Plugin packaging is the supported namespacing mechanism: skills under a
  plugin are named `<plugin-name>:<skill-name>` at runtime, and a skill can
  coexist under a bare name and a plugin name simultaneously (verified: a
  bare `hello-skill` and `my-skills:hello-skill` both load). If packaging
  this library as a plugin, internal cross-skill references must be
  rewritten to the prefixed form (see the vs-dotnet-dev install-mode naming
  table for the pattern). The `vibe` plugin namespace is reserved for
  built-ins (fatal `plugin.namespace.reserved` diagnostic).
- Renaming a skill is a breaking change: it must change the directory name,
  the frontmatter name, the README table, and every cross-skill reference —
  including vs-dotnet-dev's dependency table. Never rename without
  checking downstream references first.

## Verification protocol (run before every commit)

1. **Frontmatter**: parses as YAML with exactly two `---` delimiters,
   `name` matches the directory, description within limits, no undefined
   keys, `allowed-tools` in string form.
2. **Validator self-application**: run the checklist in
   `vibe-skill-validator/SKILL.md` against every changed skill.
3. **New-check effectiveness**: when adding a validation rule, verify it
   actually detects a known violation (regression-test the checker).
4. **Links**: all relative links resolve to files; external URLs return
   200 (fetch live, do not trust cached results).
5. **Line counts**: every `SKILL.md` under 500 lines.

Commit messages follow
[Conventional Commits](https://www.conventionalcommits.org/):
`<type>(<scope>): <description>` with types `feat`, `fix`, `docs`,
`style`, `refactor`, `test`, `chore`.

## Verifying skills in an isolated environment

A full test of discovery, precedence, and loading without touching the
real `~/.vibe`:

1. Create a test home: copy `config.toml`, `auth_mechanism.json`,
   `oidc_tokens.sealed.json`, and `cache.toml` from `~/.vibe/` into
   `<testhome>/`, and install the skills under `<testhome>/skills/`.
   Without the auth files the headless run fails with
   "Missing MISTRAL_API_KEY".
2. Run `VIBE_HOME=<testhome> vibe --trust -p "<prompt>"` (headless).
   `--trust` grants per-run trust for project-level skills and is not
   persisted. Without trust, project skills (`.vibe/skills/`,
   `.agents/skills/`) are ignored with a warning.
3. Behaviors verified this way (re-check after Vibe upgrades): project
   skills take precedence over same-named user skills; plugin skills
   coexist with same-named bare skills; `vibe` is rejected as a plugin
   name.
4. Headless runs cannot approve tool permissions: read-only checks (skill
   listing, frontmatter validation) work, but skills that need bash
   writes or user confirmations should be exercised in an interactive
   session.

## External sources to monitor

This library depends on three moving targets. Re-verify them on a
quarterly cadence, after every Vibe upgrade, and before every release:

| Source | What can drift | Action |
|---|---|---|
| Agent Skills specification ([agentskills.io](https://agentskills.io/specification)) | Frontmatter fields (`allowed-tools` is experimental), naming rules, limits | Diff against `vibe-skill-validator/references/specification-reference.md`; update the snapshot and its "Snapshot verified" date |
| Vibe releases (tool names, skill schema) | Tool availability (e.g. `web_fetch` vs. connector `open_url`), frontmatter schema, discovery order | Re-run the validator against all skills after upgrading; fix stale tool names |
| Mistral docs URLs (`docs.mistral.ai/vibe/...`) | Link rot (`docs.mistral.ai/mistral-vibe/` already went 404) | Check every URL in README, SKILL.md bodies, and `references/` files |

## Releases and versioning

- Tag releases (`v<MAJOR>.<MINOR>.<PATCH>`) and publish GitHub release
  notes. The library has no automated tracking for downstream users, so
  the release note is the only reinstall signal.
- **Release coupling**: `pgflow/vs-dotnet-dev` (the VS + .NET plugin
  suite) depends on `git-dev-workflow`, `vibe-docs-organize`, and
  `app-task-decomposer` from this library. Renaming a skill, changing
  its description semantics, or removing it is a breaking change for
  that suite: check its README dependency table and orchestrator
  (`vs-dotnet-project-setup`) whenever this library changes those
  skills, and release both sides together.

## Distribution model caveat

The README install prompt copies skill directories into the user's
Vibe skills folder. Installed copies **do not track GitHub** and go
stale silently. Consequences:

- Users must re-run the install prompt to update; say so in every
  release note.
- A skill installed this way may differ from `main`. When validating
  installed skills, compare against the repository before assuming a
  bug.

## Cross-cutting policies

- **LICENSE**: both this repository and vs-dotnet-dev keep the Apache
  2.0 template copyright line. If it is ever filled in, fill it in
  consistently in both repositories.
- **New skills**: must pass the full verification protocol above
  before being added to the README skill table; the README table must
  list every skill directory (one row per directory).
- **Out-of-repo notes**: handover or verification notes that describe
  repository state do not belong in untracked local files; either
  distill them into this repository (docs, commit messages) or delete
  them once consumed. Untracked `HANDOVER*.md` files on a single
  machine are the known failure mode to avoid.
