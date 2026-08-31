# vibe-skill-library

A collection of reusable [Mistral Vibe](https://docs.mistral.ai/mistral-vibe/) skills. Each skill is a self-contained directory following the [Agent Skills](https://agentskills.io/specification) format, ready to drop into your Vibe environment.

## Skills

| Skill | Description |
|---|---|
| [vibe-docs-organize](vibe-docs-organize/) | Organize and refactor project Markdown documentation to comply with Vibe guidelines (AGENTS.md, ADRs, `docs/` structure, README.md). |

## Installation

Copy a skill directory into your Vibe skills folder:

- **User-level** (available in all projects): `~/.vibe/skills/`
- **Project-level** (available in one project): `.vibe/skills/`

```
cp -r vibe-docs-organize ~/.vibe/skills/
```

## License

[Apache License 2.0](LICENSE)
