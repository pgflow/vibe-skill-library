# Vibe Documentation Guidelines Reference

Detailed specifications for Vibe documentation conventions. Validate against the sources listed below before applying.

## Validation Sources

| Source | URL | What to verify |
|---|---|---|
| Agents | https://docs.mistral.ai/mistral-vibe/agents-skills | AGENTS.md loading behavior, project-level vs user-level |
| Skills | https://docs.mistral.ai/vibe/code/cli/skills | Skill locations, frontmatter fields, progressive disclosure |
| Agent Skills Spec | https://agentskills.io/specification | SKILL.md format, name/description constraints, directory structure |
| Vibe AGENTS.md | https://raw.githubusercontent.com/mistralai/mistral-vibe/main/AGENTS.md | ADR routing table pattern, "small and universal" principle |
| Vibe docs structure | https://github.com/mistralai/mistral-vibe/tree/main/docs | docs/README.md as index, adr/ directory |

## AGENTS.md

- Location: project root
- Content: build commands, simulator list, Git workflow, ADR routing table, Skills reference
- Principle: "AGENTS.md should stay small and universal; domain-specific conventions belong in skills"
- ADR routing table format: markdown table with "Change area" and "ADR" columns
- The CLI loads up to two AGENTS.md files: user-level (`~/.vibe/AGENTS.md`) and the first project-level found walking up from the working directory within trusted folders

## Skills

- Location: `.vibe/skills/` or `.agents/skills/` (project-level), or `~/.vibe/skills/` (user-level)
- Structure: one directory per skill, containing `SKILL.md`
- SKILL.md frontmatter:
  - `name` (required): max 64 chars, lowercase letters/numbers/hyphens, no leading/trailing/consecutive hyphens, must match parent directory name
  - `description` (required): max 1024 chars, describe what the skill does and when to use it
  - `license` (optional): license name or reference to bundled license file
  - `compatibility` (optional): max 500 chars, environment requirements
  - `metadata` (optional): arbitrary key-value map
  - `allowed-tools` (optional, experimental): list of pre-approved tools
- Body: under 500 lines. Move detailed reference material to `references/` directory.
- Progressive disclosure: metadata loaded at startup, full body loaded on activation, references loaded on demand.
- File references: use relative paths from the skill root. Keep references one level deep.

## ADRs

- Location: `docs/adr/`
- Naming: `NNNN-kebab-case-title.md` (zero-padded number, hyphenated title)
- Standard sections: Context, Decision, Consequences, Alternatives Considered
- AGENTS.md routing table maps change areas to ADRs

## docs/README.md

- Serves as documentation index
- Lists all documents under `docs/` with brief descriptions
- Includes ADR table with number, title, and summary
- Links to AGENTS.md for ADR routing table

## Responsibility Boundary Template

Use this template to define file responsibilities during Step 3:

| File | Scope | Duplication rule |
|---|---|---|
| README.md | Project overview, features, structure, setup | Link to AGENTS.md for commands, docs/ for architecture, SKILL.md for conventions |
| AGENTS.md | Build/test commands, simulators, Git workflow, ADR routing, Skills reference | Do not describe architecture or coding conventions |
| SKILL.md | Coding patterns, gotchas, performance tips | Link to docs/ for architecture, ADR for decisions, AGENTS.md for commands |
| docs/README.md | Documentation index, ADR table | Link and summary only, no content duplication |
| docs/ARCHITECTURE.md | Design intent, component roles, data flow, key decisions summary | Link to ADR for decision details, SKILL.md for coding patterns |
| docs/adr/NNNN | Decision record (context, decision, consequences, alternatives) | Other files link here, do not copy content |

## File Mapping Template

Use this template to map current files to operations during Step 3:

| File | Operation | Reason |
|---|---|---|
| path/to/file.md | Rewrite / Move to / Delete | [reason: duplication, inaccurate terminology, etc.] |

## Verification Checklist

Use this checklist during Step 7. Apply to project documentation files (README.md, AGENTS.md, files under `docs/`) only. Skill files under `.vibe/skills/` and `.agents/skills/` are checked for link validity only — code blocks and source file paths in skill files are expected and not checked.

- Documentation uses the project's actual framework and component names (do not replace real project-specific terminology with generic alternatives — deviating from how the project works causes errors)
- Module and directory-level references only (no individual source file paths)
- No source code blocks (command examples and error messages are exceptions)
- Minimal file set (no redundant files)
- Zero content duplication across files
- Source code is the sole source of truth for implementation details
- README.md has no metadata footers (version, author)
- SKILL.md is under 500 lines
- SKILL.md name matches parent directory name
- All cross-links are valid
- No dangling references to deleted files

## Auto-generated AGENTS.md

Some tools (e.g., Laravel Boost) auto-generate AGENTS.md from a tagged template. If AGENTS.md contains tool-specific wrapper tags or generation markers, do not modify it — changes will be overwritten on the next tool run. Only verify that links remain valid after structural changes to other files.
