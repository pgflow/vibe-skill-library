# vibe-skill-library

![validate-skills](https://github.com/pgflow/vibe-skill-library/actions/workflows/validate-skills.yml/badge.svg)

A collection of reusable [Mistral Vibe](https://docs.mistral.ai/vibe/) skills. Each skill is a self-contained directory following the [Agent Skills](https://agentskills.io/specification) format, ready to drop into your Vibe environment.

## Skills

| Skill | Description |
|---|---|
| [vibe-docs-organize](vibe-docs-organize/) | Organize and refactor project Markdown documentation to comply with Vibe guidelines (AGENTS.md, ADRs, `docs/` structure, README.md). |
| [agents-md-authoring](agents-md-authoring/) | Methodology for designing, auditing, and maintaining AGENTS.md files (user-level or project-level) for AI coding agents. |
| [app-task-decomposer](app-task-decomposer/) | Decompose application development into small, self-contained task documents for execution by small models. |
| [git-dev-workflow](git-dev-workflow/) | Git and GitHub development workflow: project setup, branching, commits, PRs, and repository management. |
| [vibe-skill-validator](vibe-skill-validator/) | Create, validate, and quality-check Vibe SKILL.md files. |

See [CONTRIBUTING.md](CONTRIBUTING.md) for the maintenance guide:
verification protocol, monitored external sources, release and
cross-repository rules.

## Installation

### With Vibe (any platform: macOS, Windows 10/11, Debian)

Open Vibe in any folder and paste:

```
Install the skills from vibe-skill-library on this machine.
1. Download
   https://github.com/pgflow/vibe-skill-library/archive/refs/heads/main.tar.gz
   into a temporary directory. Do not clone the repository and do not
   keep the download.
2. For every top-level directory in the tarball that contains a
   SKILL.md, copy only that directory into my user-level Vibe skills
   folder ($VIBE_HOME/skills if $VIBE_HOME is set, else ~/.vibe/skills;
   create it if needed). Back up any existing real directory at the
   target first as *.pre-repo.bak; replace any existing symlink
   without a backup. Deploy user-level, not project-level.
3. Verify: each deployed skill has a SKILL.md whose frontmatter parses
   (a name and a description) and whose name matches its directory
   name.
4. Report which skills were deployed. The copies do not track GitHub:
   re-run this prompt to refresh them. The skills become available in
   the next session, or in the current one with /reload (in Vibe
   Desktop, a new conversation). Do not touch any other file in my
   Vibe home.
```

The prompt writes only to a temporary download and your user-level
skills folder; when Vibe runs outside your home directory, both are
outside the current folder, and Vibe asks to approve those writes.
Where outside-folder writes are refused (`outside_workdir = "deny"`,
or an unattended `vibe -p` run), the install fails: run it in an
interactive session instead.

For project-level use instead (one project only), copy the skill
directory directly under that project's `.agents/skills/`, giving
`<project>/.agents/skills/<skill-name>/SKILL.md` — the Agent Skills
standard folder, which Vibe reads alongside `.vibe/skills/`. A copy
of the whole repository does not load, project skills are read from
the folder Vibe is opened in (a trusted folder), and a skill folder
symlinked out of the project is skipped. A same-named skill in
`skill_paths` or at project level takes precedence over the
user-level copy.

### Other CLIs (non-Vibe)

The skills follow the [Agent Skills](https://agentskills.io) format:
copy a skill directory into your CLI's skills folder.

### Updating

- All platforms (copy mode): re-run the install prompt; new skill
  versions load from the next session, or in the current one with
  /reload (in Vibe Desktop, a new conversation).
