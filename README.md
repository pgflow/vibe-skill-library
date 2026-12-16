# vibe-skill-library

A collection of reusable [Mistral Vibe](https://docs.mistral.ai/mistral-vibe/) skills. Each skill is a self-contained directory following the [Agent Skills](https://agentskills.io/specification) format, ready to drop into your Vibe environment.

## Skills

| Skill | Description |
|---|---|
| [vibe-docs-organize](vibe-docs-organize/) | Organize and refactor project Markdown documentation to comply with Vibe guidelines (AGENTS.md, ADRs, `docs/` structure, README.md). |

## Installation

### With Vibe (any platform: macOS, Windows 10/11, Debian)

Open Vibe in any folder and paste:

```
Install the skills from vibe-skill-library on this machine.
1. Clone https://github.com/pgflow/vibe-skill-library.git into
   ~/GitHub/vibe-skill-library (create the parent directory if needed).
   If the directory already exists and is this repository, git pull
   instead.
2. For every top-level directory in the repository that contains a
   SKILL.md, deploy it into my user-level Vibe skills folder
   ($VIBE_HOME/skills if $VIBE_HOME is set, else ~/.vibe/skills;
   create it if needed). On macOS and Linux, replace the target
   directory with a symlink to the repository directory; back up any
   existing real directory first as *.pre-repo.bak. On Windows, copy
   instead of symlinking (symlinks need privileges), backing up the
   same way. Deploy user-level, not project-level.
3. Verify: each deployed skill has a SKILL.md whose frontmatter parses
   (a name and a description) and whose name matches its directory
   name.
4. Report which skills were deployed and the mode used — symlink
   (git pull in the repository is the deploy) or copy (re-run this
   prompt after every git pull). The skills become available in the
   next session. Do not touch any other file in my Vibe home.
```

For project-level use instead (one project only), deploy the skill
directory into that project's `.vibe/skills/`.

### Other CLIs (non-Vibe)

The skills follow the [Agent Skills](https://agentskills.io) format:
copy a skill directory into your CLI's skills folder.

### Updating

- macOS / Linux (symlink mode): `git pull` in the repository IS the
  deployment; new skill versions load from the next session.
- Windows (copy mode): `git pull`, then paste the install prompt again.

## License

[Apache License 2.0](LICENSE)
