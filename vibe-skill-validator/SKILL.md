---
name: vibe-skill-validator
description: >
  Create, validate, and quality-check Vibe SKILL.md files. Standardizes skill
  structure, frontmatter compliance, section completeness, user confirmation
  classification, and link validity. USE FOR: creating a new Vibe skill,
  reviewing or validating an existing skill, checking skill quality after
  edits, auditing multiple skills for compliance. DO NOT USE FOR: editing
  project source code or documentation — this skill only creates and
  validates skill files.
---

# Vibe Skill Validator

Create, validate, and quality-check Vibe SKILL.md files. This skill
standardizes the structure and quality checks that Vibe skills should pass
before use.

## Target Audience

Developers who create or maintain Vibe skills. Requires familiarity with the
`skill-creator` skill and basic understanding of SKILL.md frontmatter format.

## Scope and Boundaries

This skill creates and validates SKILL.md files only. It does not modify
project source code (`.cs`, `.xaml`, `.csproj`, etc.) or project documentation
(`.md` files outside skill directories).

## Skill Creation Workflow

When creating a new skill, gather requirements in order:

1. **Name** — a slug (lowercase, hyphens, max 64 chars, must match the
   directory name). Ask the user if not provided.
2. **Scope** — project (`.vibe/skills/` or `.agents/skills/`) or global
   (`~/.vibe/skills/`). Ask the user if not obvious.
3. **Description** — 1-1024 chars. Use the format: `USE FOR: ... DO NOT USE
   FOR: ...`. This is the routing text the model sees before loading.
4. **Body** — write the skill instructions using the recommended section
   structure below.

### Recommended Section Structure

Order sections as follows. Not all sections are required for every skill,
but include them when applicable.

1. **Target Audience** — who the skill is for and what they need to know.
2. **Scope and Boundaries** — what the skill does and does not modify.
   Always state whether source code is edited.
3. **User Confirmation** — list operations requiring user approval. Classify
   operations as confirmation-required (irreversible, external systems) or
   no-confirmation (read-only, reversible local).
4. **Prerequisites** — tools, config, or environment requirements. Include
   config.toml connector examples if connectors are needed.
5. **Workflow / Instructions** — the main body of the skill.
6. **When to Re-run** — when the skill should be re-executed (if applicable).

## Validation Checklist

After creating or editing a SKILL.md file, run these checks. Report each as
pass or fail with a one-line reason.

### Frontmatter

- [ ] `name` field exists: lowercase letters, numbers, and hyphens only,
  1-64 chars, matches parent directory name. Must not start or end with a
  hyphen, and must not contain consecutive hyphens (`--`).
- [ ] `description` field exists: 1-1024 chars. Recommended: includes `USE
  FOR` and `DO NOT USE FOR`. Use imperative phrasing and user-intent keywords.
- [ ] `user-invocable` is `true` (default) unless the skill is model-only.
- [ ] `allowed-tools` lists only necessary tools (optional field).
- [ ] `license` field, if present, is a license name or reference (optional).
- [ ] `compatibility` field, if present, is 1-500 chars (optional).
- [ ] `metadata` field, if present, is a map of string keys to string values
  (optional).
- [ ] No undefined frontmatter keys (valid keys: `name`, `description`,
  `user-invocable`, `allowed-tools`, `license`, `compatibility`, `metadata`).


### Body

- [ ] Total line count under 500.
- [ ] `## Target Audience` section present.
- [ ] `## Scope and Boundaries` section present. States whether source code
  is edited or not.
- [ ] `## User Confirmation` section present if the skill performs any
  irreversible or external operation.
- [ ] Confirmation classification: read-only and reversible local operations
  are marked as no-confirmation; irreversible and external operations are
  marked as confirmation-required.
- [ ] `## Prerequisites` section present if the skill has dependencies.
- [ ] Connector config examples included if the skill requires connectors
  (e.g., `github_app`, `mdn`, `microsoft-learn`).

### Links

- [ ] All relative links in the body resolve to existing files.
- [ ] `references/` directory and referenced files exist if mentioned.

### Quality

- [ ] Source code edit restriction is explicitly stated (edits or does not
  edit `.cs`, `.xaml`, `.csproj`, etc.).
- [ ] Target audience is clearly defined.
- [ ] Confirmation requirements distinguish read-only/reversible from
  irreversible/external operations.
- [ ] Error recovery guidance included where applicable (e.g., MCP server
  unavailable, authentication failure, trust folder not set).
- [ ] Description uses imperative phrasing and user-intent keywords for
  reliable skill triggering.
- [ ] Estimated token count of body is under 5000 (recommended).

### Validation Tools

The official `skills-ref` tool can validate frontmatter and naming
conventions:

```
skills-ref validate ./my-skill
```

See https://github.com/agentskills/agentskills/tree/main/skills-ref

## Target Selection

At the start, use `ask_user_question` to let the user choose which skills to
validate:

- **Global skills only** — validate all skills under `~/.vibe/skills/`
- **Project skills only** — validate all skills under `.vibe/skills/` and
  `.agents/skills/` in the project directory
- **All skills** — validate both global and project skills
- **Specific global skill** — validate a single global skill selected from
  a list of all discovered skills under `~/.vibe/skills/`. Use
  `ask_user_question` with multiSelect=false to let the user pick one.
- **Multiple global skills** — validate multiple global skills selected
  from a list of all discovered skills under `~/.vibe/skills/`. Use
  `ask_user_question` with multiSelect=true to let the user pick multiple.

Discover available skills by listing directories:

```
# Global skills
ls -d ~/.vibe/skills/*/SKILL.md 2>/dev/null

# Project skills
ls -d .vibe/skills/*/SKILL.md .agents/skills/*/SKILL.md 2>/dev/null
```

Present the discovered skills to the user before running validation. If no
skills are found in a selected scope, inform the user and skip that scope.

## Validation Execution

Before validating, fetch the latest specification from the official reference
pages listed in [references/specification-reference.md](references/specification-reference.md).
Web pages are updated over time — do not rely on cached content. Use `web_fetch`
to retrieve the current specification and compare against the validation
checklist.

Use `bash`, `grep`, and `read_file` to run checks. Example commands:

```
# Frontmatter
head -10 SKILL.md
grep -m1 '^name:' SKILL.md
wc -l SKILL.md

# Sections
grep -c '^## Target Audience' SKILL.md
grep -c '^## Scope and Boundaries' SKILL.md
grep -c '^## User Confirmation' SKILL.md
grep -c '^## Prerequisites' SKILL.md

# Links
grep -oE '\]\([^)]+\)' SKILL.md

# Source code edit restriction
grep -i 'source code\|\.cs\|\.xaml\|\.csproj' SKILL.md

# Connector mentions
grep -i 'connector\|github_app\|mdn\|microsoft-learn' SKILL.md
```

For link validation, extract each relative link target and verify the file
exists with `test -f`.

## Report Format

Report results as a table:

```
| Check | Result | Notes |
|---|---|---|
| name matches dir | PASS | name: my-skill, dir: my-skill |
| description present | PASS | 120 chars, USE FOR/DO NOT USE FOR included |
| lines under 500 | PASS | 287 lines |
| Target Audience | PASS | present |
| Scope and Boundaries | PASS | source code restriction stated |
| User Confirmation | FAIL | section missing but skill has irreversible ops |
| Links | PASS | 3 links, all resolve |
```

For each FAIL, provide a specific improvement suggestion. After reporting,
offer to fix the issues if the user wants.
