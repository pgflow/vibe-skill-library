---
name: vibe-docs-organize
description: >
  Organize and refactor project Markdown documentation to comply with Vibe
  official guidelines and best practices. USE FOR: setting up or cleaning
  up README.md, AGENTS.md, ADRs, and the docs/ structure in any project, and
  eliminating duplication across Markdown files. Performs file moves,
  creation, edits, and deletions, so it always asks for approval first. DO
  NOT USE FOR: editing project source code, or rewriting skill files under
  .vibe/skills/ or .agents/skills/ (those are only verified, never modified).
user-invocable: true
allowed-tools: read_file grep bash edit write_file web_fetch
---

# Vibe Docs Organize

Organize project Markdown documentation according to Vibe official guidelines and general best practices. Perform actual file moves, creation, edits, and deletions.

For detailed Vibe guideline specifications, validation sources, and templates, see [references/guidelines.md](references/guidelines.md).

## Target Audience

Developers setting up or cleaning up project documentation (README.md,
AGENTS.md, ADRs, `docs/` structure) in any project.

## Scope and Boundaries

This skill creates, moves, edits, and deletes **project documentation
files** (README.md, AGENTS.md, and files under `docs/`). It does not
modify project source code. It never rewrites, moves, or deletes skill
files under `.vibe/skills/` or `.agents/skills/` — those are verified
only (see [Skill File Handling](#skill-file-handling)).

## User Confirmation

- No confirmation needed (read-only): surveying files, fetching
  guideline pages, presenting the analysis.
- Confirmation required (irreversible): file deletions, moves, and
  rewrites. Step 3 presents a file mapping table and execution
  proceeds only after the user approves it.

## Prerequisites

- `read_file`, `grep`, `bash`, `edit`, and `write_file` tools available.
- Network access for fetching the guideline pages in Step 2. `web_fetch` is
  the built-in tool; when it is unavailable or disabled, fall back to the
  `web_search` connector's `open_url`.

## Hard Constraints

These constraints take highest priority and must not be overridden. They apply to **project documentation files** (README.md, AGENTS.md, and files under `docs/`). They do **not** apply to skill files under `.vibe/skills/` or `.agents/skills/`. See [Skill File Handling](#skill-file-handling) below.

1. **Project-accurate terminology**: Use the project's actual frameworks, libraries, and component names in documentation. Do not replace real project-specific terminology (e.g., Eloquent, Artisan, facade) with generic alternatives — deviating from how the project actually works introduces inaccuracies and causes errors. Do not reference individual source file paths; module and directory-level references are acceptable.
2. **No source code blocks**: Do not embed source code blocks in any Markdown file. Error messages and command examples are exceptions.
3. **Minimal files**: Create only the minimum set of Markdown files appropriate for the project.
4. **Zero duplication**: No content duplication between Markdown files, or between Markdown files and source code. Information that should have source code as its sole source of truth must not be copied into Markdown.

## Skill File Handling

Skill files under `.vibe/skills/` and `.agents/skills/` (SKILL.md and referenced files such as `rules/` or `references/`) describe domain-specific development rules. The Hard Constraints above do not apply to them. Skill files may contain framework-specific content and code examples — these are educational pattern illustrations, not copies of project source code.

Do **not** rewrite or modify skill file content. Only verify the following and report issues to the user:

- Frontmatter compliance: `name` matches parent directory name, `description` is present and within 1024 chars, body is under 500 lines.
- Link validity: all relative links resolve to existing files.

Do not delete or move skill files.

## Vibe Guidelines Summary

Apply the following Vibe official guidelines. For full details and validation sources, see [references/guidelines.md](references/guidelines.md).

- Place AGENTS.md at the project root. Keep it small and universal: build commands, simulators, Git workflow, and other information agents need. Link to Skills for domain-specific rules.
- Place domain-specific development rules in Skills under `.vibe/skills/` or `.agents/skills/` as directory-per-skill.
- SKILL.md must have YAML frontmatter with `name` and `description` (required). Name: lowercase, numbers, hyphens, max 64 chars, must match parent directory name. Description: max 1024 chars. Keep SKILL.md under 500 lines. Move detailed references to `references/`.
- Place ADRs in `docs/adr/` with `NNNN-kebab-case-title.md` naming.
- `docs/README.md` serves as documentation index: list docs and ADR table.
- AGENTS.md must have an ADR routing table mapping change areas to ADRs.

## Workflow

### Step 1: Survey and Read

1. Search for all Markdown files in the project (exclude build output and VCS directories).
2. Read each project documentation file in full (README.md, AGENTS.md, files under `docs/`). Identify content and duplication across files. For skill files under `.vibe/skills/` or `.agents/skills/`, check frontmatter presence, line count, and link structure only — do not evaluate or modify their content.
3. For source code: do NOT read in full. Use grep or targeted search to verify that documentation claims match the implementation. This verification is for accuracy only, not for copying source code into Markdown.
4. If contradictions are found, record them specifically and mark the file as a deletion candidate. Do not mark skill files as deletion candidates.

### Step 2: Validate Vibe Guidelines

Fetch the Vibe official pages listed in [references/guidelines.md](references/guidelines.md#validation-sources) and verify the guidelines above are current.

### Step 3: Present Analysis

Present the following before making changes:

1. **Directory structure and naming conventions**: Vibe recommended structure, with citation of which part of the prompt guidelines and validation results each point is based on.
2. **Responsibility boundary table**: Define each file's scope and the single source of truth for duplicated content.
3. **File mapping table**: Map current Markdown files to operations (move, edit, delete), with section-level detail on what moves where and why.

### Step 4: Structural Changes

Execute structural changes first:
- Delete unnecessary files. Do not delete skill files under `.vibe/skills/` or `.agents/skills/`.
- Create directories.
- Move existing files to their target locations. Do not move skill files.

### Step 5: Create docs/ Content

Create or update under `docs/`:
- **Documentation index** (`docs/README.md`): List all documents and ADR table.
- **Technical document** (`docs/ARCHITECTURE.md` or equivalent): Describe design intent, component roles, and data flow in prose. Must not duplicate content from other files.

### Step 6: Rewrite Root and Skill Files

Rewrite the following, eliminating all duplication:
- **README.md**: Project overview, features, structure, setup. Remove version numbers, author names, and other metadata footers. Link to other files for details.
- **AGENTS.md**: Build commands, simulators, Git workflow, ADR routing table, Skills reference. Keep small and universal. If AGENTS.md is auto-generated by a tool, do not modify it — the content will be overwritten. To determine whether AGENTS.md is auto-generated, check for tool-specific wrapper tags (e.g., `<laravel-boost-guidelines>`) or generation markers at the top of the file. If present, treat the file as auto-generated and skip modification. If absent, rewrite it following the guidelines above.
- **SKILL.md** (if present): Verify frontmatter compliance, line count (under 500 lines), and link validity only. Do not rewrite or modify SKILL.md content. Do not modify files linked from SKILL.md (such as `rules/` or `references/`).

All cross-references must use relative links. Duplication across files must be zero.

### Step 7: Verify

Run the following checks on project documentation files (README.md, AGENTS.md, files under `docs/`):

1. All cross-links are correct and targets exist.
2. No dangling references to deleted files.
3. No source code blocks remain (command examples and error messages are exceptions).
4. No individual source file path references remain.

For skill files under `.vibe/skills/` or `.agents/skills/`, verify link validity only. Code blocks and source file path references in skill files are expected and are not checked.

For auto-generated AGENTS.md (identified by tool-specific wrapper tags or generation markers as described in Step 6), verify link validity only. Code blocks and source file path references in auto-generated files are expected and are not checked, since the file cannot be modified without being overwritten.

### Step 8: Report

Report the final file list with:
- Each file path and line count
- Change summary for each file
