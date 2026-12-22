---
name: git-dev-workflow
description: >
  Git and GitHub development workflow: project setup, branching, commits, PRs,
  and repository management. USE FOR: initializing a git repository, creating
  branches, making commits following conventions, authenticating gh CLI,
  creating GitHub repositories, opening and managing pull requests, leveraging
  the GitHub connector for issue/PR operations. DO NOT USE FOR: git internals,
  rebase workflows, or advanced git plumbing beyond standard development flow.
  Editing project source code — this skill manages repository operations only.
---

# Git Development Workflow

## Target Audience

Developers who want to manage Git repositories and GitHub workflows through
Vibe. Requires basic Git knowledge (init, commit, branch) and the ability to
complete `gh auth login` independently. If you are new to Git, familiarize
yourself with basic commands first.

## Scope and Boundaries

This skill manages Git and GitHub repository operations only. It does not
modify project source code (`.cs`, `.xaml`, `.csproj`, etc.). Documentation
files (`.md`, files under `docs/`) may be edited when needed to keep them
aligned with repository state (for example, updating the Git workflow section
in AGENTS.md). If source code changes are required, handle them outside this
skill.

## User Confirmation

The following operations are irreversible or affect external systems.
Always confirm with the user via `ask_user_question` before executing:

- `git push` — confirm target branch and content; obeys Vibe's
  one-push-per-session-per-branch limit
- `gh repo create` — confirm repository name, visibility (private/public),
  and that push is intended
- `gh pr create` — confirm PR title, body, and target branch
- `gh pr merge` — confirm merge strategy (squash/merge/rebase) and branch deletion
- `git rebase` — confirm rebase target and potential impact on collaborators

Local-only operations (git init, git add, git commit, git branch, git
checkout/switch, git status, git log, git diff) do not require confirmation.
Show the user what will be committed via git status before committing, but
do not ask for explicit approval.

Never run external operations (push, repo create, PR create, PR merge) as
part of an automated sequence without explicit user approval.

Guide for starting and operating a Git-based software development project.
Covers repository initialization, branching strategy, commit conventions, gh
CLI authentication, GitHub repository creation, and pull request workflows.

## Prerequisites

- Git installed and available on PATH (`git --version`)
- gh CLI installed (`gh --version`); authenticate as described in
  [gh CLI Authentication](#gh-cli-authentication) before using GitHub features
- GitHub connector (`github_app`) enabled in `.vibe/config.toml` for
  PR/issue operations via MCP tools. If not configured, add:
  `connectors = [{ name = "github_app", disabled = false }]`

## Project Setup

### Initialize a Git Repository

If the project directory has no `.git`, verify that `.gitignore` is present
and correctly excludes build artifacts, dependencies, and IDE files. Never
commit `bin/`, `obj/`, `node_modules/`, `.vs/`, or similar generated
directories. After verifying, proceed:

```
git init
git add -A
git commit -m "chore: initial commit"
```

Verify `.gitignore` exists and excludes build artifacts, dependencies, and
IDE files before the initial commit. Never commit `bin/`, `obj/`, `node_modules/`,
`.vs/`, or similar generated directories.

### Remote Repository (Optional)

After initializing a local repository, ask the user whether they want to
create a GitHub remote. Local-only management is a valid choice — do not
assume a remote is required.

If the user chooses local-only:
- Skip GitHub repository creation and PR workflow steps
- Branching and commit conventions still apply

If the user chooses to create a remote:
- Proceed to "Create a GitHub Repository" below

### Create a GitHub Repository

After `gh auth login` (see below), ask the user for the repository name and
visibility (private or public) before creating a remote repository. This is
an irreversible operation that creates a public-facing resource — never run
it without explicit user confirmation:

```
gh repo create <name> --private --source=. --remote=origin --push
```

Options:
- `--public` instead of `--private` for public repositories
- `--source=.` uses the current directory
- `--remote=origin` sets the remote name
- `--push` pushes the initial commit to the remote

### Adding a Remote to an Existing Local Repository

If a local repository already exists (commits present) but no remote is
configured, offer to create a GitHub remote. Check with:

- `git remote -v` — if empty, no remote is configured
- `gh auth status` — verify GitHub authentication

If the user wants a remote, confirm repository name and visibility, then:

```
gh repo create <name> --private --source=. --remote=origin --push
```

## gh CLI Authentication

gh CLI requires authentication before any GitHub operation. `gh auth login`
is interactive (browser authentication) — it cannot be completed by the
agent; the user must run it in a terminal. Prompt details vary by gh
version, so follow the official gh documentation rather than the steps
printed here. This section is the single authoritative description of the
login procedure in this skill; other sections reference it.

Verify authentication:

```
gh auth status
```

## Branching Strategy

Use a simple main + feature branch model:

- `main` — stable, production-ready code. Never commit directly to main.
- `feature/<name>` — new features
- `fix/<name>` — bug fixes
- `chore/<name>` — maintenance tasks
- `docs/<name>` — documentation changes

### Create and Switch Branches

```
git checkout -b feature/add-login
```

Or with the newer syntax:

```
git switch -c feature/add-login
```

### Keep Branches Up to Date

Before starting work, ensure the feature branch is based on the latest main.
Confirm with the user before rebasing, as it rewrites commit history:

```
git switch main
git pull origin main
git switch feature/add-login
git rebase main
```

## Commit Conventions

Follow Conventional Commits for clear, parseable history:

```
<type>(<scope>): <description>
```

### Types

| Type | Use for |
|---|---|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation only |
| `style` | Formatting, no code change |
| `refactor` | Code restructuring, no behavior change |
| `test` | Adding or fixing tests |
| `chore` | Build, deps, tooling, config |

### Examples

```
feat(auth): add OAuth2 login flow
fix(api): handle null response from /users endpoint
docs(readme): update setup instructions
chore(deps): bump CommunityToolkit.Mvvm to 8.4.3
```

### Commit Body

For complex changes, add a body after a blank line:

```
fix(nav): resolve frame navigation crash on back button

The crash occurred when RootFrame back-stack was empty. Added a
guard check before calling GoBack().
```

## Pull Request Workflow

### 1. Create a Branch and Make Changes

```
git switch -c feature/add-todo-item
# ... make changes ...
git add -A
git commit -m "feat(todo): add todo item creation"
```

### 2. Push to Remote

Confirm with the user before pushing. This publishes changes to the remote
and is irreversible:

```
git push -u origin feature/add-todo-item
```

### 3. Create a Pull Request

Confirm the PR title, body, and target branch with the user before creating:

```
gh pr create --title "Add todo item creation" --body "Description of changes"
```

The PR body should include:
- Summary of changes
- Related issue (if any): `Closes #123`
- Testing notes

### 4. Review and Merge

Confirm the merge strategy with the user before merging. Merging is
irreversible on most platforms:

```
gh pr view                    # View PR details
gh pr view --web              # Open in browser
gh pr checks                  # View CI status
gh pr merge --squash --delete-branch
```

Merge strategies:
- `--squash` — combine all commits into one (recommended for feature branches)
- `--merge` — create a merge commit
- `--rebase` — rebase commits onto main

## GitHub Connector

Vibe has a built-in `github_app` connector that provides MCP tools for
GitHub operations (issues, PRs, repos). It is auto-discovered when using
the Mistral provider, but should be explicitly enabled in
`.vibe/config.toml`:

### Check Connector Status

```
/mcp
```

This shows all MCP servers and connectors. Look for the `github_app`
connector.

### Enable the Connector

If the `github_app` connector is not active, add it to `.vibe/config.toml`:

```toml
connectors = [
    { name = "github_app", disabled = false },
]
```

Then restart Vibe to load the connector.

### Connector vs gh CLI

| Scenario | Use |
|---|---|
| Quick PR/issue lookup in chat | GitHub connector (MCP tools) |
| Complex repo creation, auth, settings | gh CLI |
| Automated workflow in skills | gh CLI (more reliable, no MCP dependency) |

Prefer gh CLI for operations that require authentication setup or complex
flag combinations. Use the connector for quick reads (list issues, check PR
status) when it is available.

## Vibe-Specific Notes

### Commit Signatures

Vibe can add a "Co-Authored-By" signature to commits it creates itself
(`include_commit_signature = true` in config.toml, the default). Commits made
through the `bash` tool's `git commit` are plain git commits — the signature
is NOT appended automatically, so add the trailer yourself when wanted.

### git push

There is no per-session push limit in current Vibe; `git push` behaves like
plain git (subject to the remote's branch protection rules). Push whenever
ready.

### Worktree Support

Vibe supports git worktrees via `--worktree`:

```
vibe --worktree feature/add-todo
```

This creates a worktree under `~/.vibe/worktrees/` with a `vibe/`-prefixed
branch. For exact branch naming and the worktree lifecycle (create, claim,
remove), load the built-in `vibe:worktree` skill. Useful for parallel work on
multiple features.

### Sensitive Files

Never read or edit `.env` files. If GitHub tokens are needed, instruct the
user to set them in `~/.vibe/.env` manually.

## Error Recovery

### Git Identity Not Set

If `git commit` fails with "Author identity unknown", configure Git identity
before retrying:

```
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

For GitHub users with email privacy enabled, use the noreply format:
`<id>+<login>@users.noreply.github.com`. Find the ID via `gh api user --jq '.id,.login'`
after authentication.

### gh CLI Authentication Failure

If `gh auth status` reports not logged in, the user must run
`gh auth login` in a terminal (see
[gh CLI Authentication](#gh-cli-authentication) — the procedure is
interactive and cannot be run through Vibe). If the browser does not
open, copy the one-time code from the terminal and enter it at
https://github.com/login/device.

### Merge or Rebase Conflict

If `git rebase` or `git merge` reports conflicts:

1. `git status` — see conflicted files
2. Edit each conflicted file to resolve markers (`<<<<<<<`, `=======`, `>>>>>>>`)
3. `git add <file>` — mark as resolved
4. `git rebase --continue` or `git merge --continue`

To abort and return to the previous state: `git rebase --abort` or
`git merge --abort`.

### git push Rejected (Non-Fast-Forward)

If `git push` is rejected, the remote has commits not in the local branch.
Pull and rebase before retrying:

```
git pull --rebase origin <branch>
git push
```
