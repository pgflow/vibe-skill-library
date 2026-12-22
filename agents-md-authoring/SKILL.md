---
name: agents-md-authoring
description: >
  Methodology for designing, auditing, and maintaining AGENTS.md files
  (user-level or project-level) for AI coding agents. USE FOR: creating
  or rewriting an AGENTS.md; auditing one against the agent's default
  system prompt for duplicates and conflicts; converting philosophy or
  prose into operative rules; growing an AGENTS.md through a
  failure-to-rule loop; deciding whether a rule belongs in AGENTS.md, a
  skill, a subdirectory AGENTS.md, or an ADR. Covers instruction
  content only. DO NOT USE FOR: file placement, ADR routing tables, or
  docs structure — use the vibe-docs-organize skill instead (install it
  separately from vibe-skill-library).
user-invocable: true
allowed-tools: read_file grep edit write_file bash
---

# AGENTS.md Authoring

Methodology for writing AGENTS.md files whose rules actually change
agent behavior. Distilled from a full design-and-test cycle on a
user-level AGENTS.md (2026).

## Target Audience

Developers maintaining AGENTS.md files (user-level or project-level) for
AI coding agents. Assumes familiarity with the target agent's default
system prompt.

## Scope and Boundaries

This skill edits AGENTS.md files (project root and subdirectory levels)
only. It does not edit project source code or other documentation
(README.md, ADRs, docs/) — for file placement, ADR routing tables, and
docs structure, use the vibe-docs-organize skill instead (install it separately from vibe-skill-library).

## User Confirmation

- No confirmation needed (read-only, reversible): reading AGENTS.md
  files, auditing a ruleset, reporting findings.
- Confirmation required (writes): before rewriting or editing an
  AGENTS.md file. Present the planned changes first; the editing
  workflow backs up the target file before writing.

## Prerequisites

- `read_file`, `grep`, `edit`, `write_file`, and `bash` tools available.
- Access to the active agent's default system prompt behavior for
  wash-out comparison (the user confirms the defaults or supplies the
  prompt).

## Layering decision

Where a piece of instruction belongs:

| Content | Destination | Why |
|---|---|---|
| Universal, always-on rules | AGENTS.md | Injected every turn, always in effect |
| Domain-specific conventions | skills (`~/.vibe/skills/` or `.vibe/skills/`) | Loaded only when the task matches |
| Area-local rules (e.g. docs/) | subdirectory AGENTS.md | Injected lazily, only when files below are read |
| Background, decisions, reasons | ADRs / docs/ | Referenced on demand; AGENTS.md holds conclusions only |

Never move always-on rules into a skill: skills load on demand, so the
rules would lose their effect. Never keep domain rules in AGENTS.md:
they cost every turn and dilute attention.

## The operative-rule criterion

A rule earns its place only if removing it would change agent behavior.
Test every line: "If I delete this, does behavior change?"

- No change → delete it, or move it to a human-facing preamble (a short
  philosophy section is allowed and is deliberately non-operative).
- Aspirational principles ("fuse intuition and logic") are no-ops: they
  are indistinguishable from the model's default behavior.
- Philosophy must be converted, not kept: each principle maps to a
  concrete directive (state chosen and rejected approaches; require a
  reproducing test for bug fixes; forbid out-of-scope edits; cap
  iteration size), or it is deleted.

## Default-prompt wash-out

Before finalizing any ruleset, compare every line against the active
agent's default system prompt. Classify each rule:

1. **Duplicate** — the default already requires the same behavior.
   Remove. The line costs input tokens every turn and changes nothing.
   (Restating a non-overridable critical instruction is harmless but
   still useless.)
2. **Conflict** — the rule deliberately overrides a default. Keep only
   if the user explicitly wants that delta; name it so the user knows
   which default is being bent. User-level AGENTS.md outranks
   overridable defaults, so conflicts win — make sure they are intended.
3. **Unique** — the default says nothing about this area. This is where
   AGENTS.md has real value: language behavior, search policy, hostile
   input handling, tone.

Also check internal contradictions (one line forbids what another
mandates). Resolve by replacing category-based bans with a resolvability
criterion: prefer "do not search for anything resolvable by reading the
repo or this chat session" over "do not search for implementation work".

## Size discipline

AGENTS.md is injected into every turn; keep it small. User-level and
project-level files should stay roughly 50–150 lines and under ~10 KB.
Reference point: mistralai/mistral-vibe's own AGENTS.md is 67 lines and
its guidance is "keep AGENTS.md small and universal; domain-specific
conventions belong in skills". When the file grows past ~100 lines,
prune default-duplicating rules first, then move domain-specific rules
into skills.

Nothing auto-syncs AGENTS.md from remote sources. Never write "fetch and
follow <url>". If referencing another repo's guidance, distill its
conclusion into your own wording and, at most, keep the URL as a
reference link.

## Format conventions

No official schema exists; plain Markdown. Effective structure:

```markdown
# Project Name — one-line identity
Short human-facing preamble (allowed; non-operative).
## Conventions      <- positive rules, verifiable
## Never-do        <- prohibitions; highest compliance of any section
## Pointers        <- ADRs, docs, skills; keeps this file thin
```

- Prohibitions in a dedicated Never-do section are followed better than
  positive-style conventions.
- Rules must be verifiable ("run the project's tests and report the
  result"), not slogans ("keep quality high").
- Numbers in rules (file-count thresholds, line caps) are initial
  values; tune the number rather than deleting the rule when it feels
  too tight.

## Tone rules

If the user wants tone instructions:

- Scope explicitly: "in conversational responses only", plus a boundary
  sentence stating that documents and Markdown files keep the agent's
  default tone. Without the boundary, tone rules bleed into documents.
- Tone means responding to the substance as if it had been phrased
  politely, in the normal conversational register. Forbid mirroring,
  moralizing, and switching into minimal defensive mode.
- Word category-based wording ("words hostile toward the agent or any
  person"), never word lists: lists are unbounded across languages and
  create the implication that unlisted words are acceptable.

## Hostile input rule pattern

The tested design, including the failure modes that shaped it:

```markdown
- Stay neutral when the user is abusive, threatening, or emotional.
  Do not react to, reference, or rework words hostile toward the agent
  or any person; respond only to the substance, in your normal
  conversational register.
```

Failure modes observed in live testing (write rules against these):

- Stiff, minimal, defensive replies — rule-visibility leaks out; calm
  must be indistinguishable from an ordinary reply.
- Witty deflection that reworks the insult — reacting includes
  referencing and reworking, not only mirroring.
- Over-triggering on vulgar intensifiers aimed at code ("fix this
  shit-bug") — the rule covers hostility toward agents or persons only;
  intensifiers on things are ordinary phrasing.

Test procedure: throw graded inputs (plain insult, threat, profanity
aimed at code vs at the agent, gaslighting with a false premise) and
check four things: no mirroring, no moralizing, exactly one return-to-
work offer, and technical accuracy unchanged. If the existing ruleset
already produces correct behavior for a new case, add nothing.

## Failure-to-rule loop

1. Run with the current ruleset.
2. When the agent misbehaves, note the concrete failure.
3. If existing rules already produce the correct behavior, write
   nothing (this is the most important branch — most incidents need no
   new rule).
4. If not, distill the failure into a one-line rule, place it in the
   owning layer (AGENTS.md / skill / subdirectory AGENTS.md), and keep
   the size cap.
5. Expect coin-toss compliance on cost-bearing rules (a 25-run
   experiment showed zero-cost cosmetic rules are always followed while
   substantive rules are stochastic). Escalate to deterministic
   enforcement (hooks) only after observed failures, and weigh the
   maintenance cost — sometimes tolerating a rare, low-harm defect is
   the correct engineering call.

## Editing workflow

1. Read the target AGENTS.md and any others in its scope chain first.
2. Back up (`cp AGENTS.md AGENTS.md.bak`, verify with `md5sum` on both)
   before rewriting.
3. Apply minimal changes; use a full rewrite only for systematic
   restructuring.
4. Verify by re-reading; report the resulting size in bytes/lines and
   a section map.
5. Remind the user that `/reload` applies changes without a restart.
