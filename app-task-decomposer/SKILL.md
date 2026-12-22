---
name: app-task-decomposer
description: >
  Decompose application development into small, self-contained task
  documents for execution by small models. USE FOR: planning new features,
  new applications, or major refactors where task delegation to a small
  model is desired. Produces task documents in docs/tasks/ that specify
  exact files, patterns, and acceptance criteria. DO NOT USE FOR:
  implementing code directly or editing project source files.
user-invocable: true
allowed-tools: read_file grep bash edit write_file task ask_user_question
---

# App Task Decomposer

Break application development work into small, self-contained task documents
that a small model (e.g., Mistral Small, Devstral Small) can execute without
making architectural decisions.

## Target Audience

Developers who want to leverage a large model for planning and a small model
for implementation. The large model decomposes work into task documents;
the small model reads each document and implements it exactly as specified.

## Scope and Boundaries

This skill creates task documents under `docs/tasks/` only. It does not
modify project source code. Task documents describe what to build — they
do not contain full code implementations.

## User Confirmation

- No confirmation needed (read-only, reversible): analyzing the request
  and drafting the task plan.
- Confirmation required: before writing task documents into `docs/tasks/`,
  and before delegating execution to a subagent. Present the task plan first.

## Prerequisites

- `task` (subagent delegation) and `ask_user_question` tools available.
- A project with a `docs/` directory (created if missing) for task documents.

## Hard Constraints

1. **Self-contained tasks**: Each task document must specify exact file
   paths, class names, method signatures, and namespaces. The small model
   must not need to make architectural decisions or explore the codebase.
2. **Pattern references**: Each task must reference at least one existing
   pattern by file path (when the codebase is non-empty) so the small model
   can match conventions without reading the entire project.
3. **No full implementations**: Task documents describe what to build, not
   every line of code. Include class names, method signatures, and key
   behaviors — leave routine implementation to the small model.
4. **Ordered dependencies**: Tasks must be numbered sequentially and list
   their dependencies. A task's dependencies must precede it in numbering.
5. **One file per task**: Each task targets one file or one tightly-coupled
   set of files. Do not combine unrelated files into a single task.

## Task Document Template

Every task document must use this structure:

```markdown
# Task NNNN: [Title]

## Goal
[1-2 sentences describing what this task builds]

## Dependencies
- Task XXXX (if any — must be completed first)

## Files to Create
- `path/to/file.ext` — [high-level description]

## Files to Modify
- `path/to/file.ext` — [what to change, which section]

## Implementation Specification
[Class names, method signatures, namespaces, key behaviors. Detailed
enough that no architectural decisions are needed by the implementing
model.]

## Patterns to Follow
- See `path/to/existing-file.ext` for [pattern name]
- [Additional patterns with file paths]

## Acceptance Criteria
- [ ] [criterion 1]
- [ ] [criterion 2]

## Context
[Minimal background — only what the small model needs to understand.]
```

## Workflow

### Step 1: Analyze Requirements

1. Read the user's request and identify what to build.
2. Determine the project type (desktop app, library, web API, console app)
   and the technology stack.
3. If the request is ambiguous, use `ask_user_question` to clarify scope,
   features, and priorities before proceeding.

### Step 2: Survey Existing Codebase

1. Use the `task` tool with the `explore` subagent to understand the
   current project structure, conventions, and patterns.
2. Identify key patterns the small model should follow: naming
   conventions, error handling style, MVVM structure, service interfaces,
   etc.
3. Record the file paths of representative examples for each pattern —
   these become "Patterns to Follow" references in task documents.

### Step 3: Design Task Breakdown

1. Break the work into ordered tasks following the Hard Constraints above.
2. For each task, determine:
   - Which file(s) to create or modify (exact paths)
   - What classes, methods, and namespaces to define
   - Which existing patterns to reference
   - Which prior tasks it depends on
   - Acceptance criteria that verify completion
3. Tasks should be sized for a small model: one file or one tightly-coupled
   file set per task, no architectural decisions required.

### Step 4: Present Task List

Present the task list to the user before writing any files:

1. Show a summary table with columns: ID, Title, Dependencies, Files.
2. Ask the user for approval to write the task documents.
3. Ask which execution mode the user prefers:
   - **Interactive**: User switches model and agent manually, executes
     tasks one by one.
   - **Programmatic**: User runs `vibe -p "..." --agent implement --auto-approve`
     for each task.
4. Recommend a small model based on the task types (Mistral Small for
   general reasoning, Devstral Small for coding-focused tasks).

### Step 5: Write Task Documents

1. Create the `docs/tasks/` directory if it does not exist.
2. Write one markdown file per task using the Task Document Template above.
   File naming: `NNNN-kebab-case-title.md` (zero-padded number).
3. Create or update `docs/tasks/README.md` as a task index:
   - List all tasks with their status (pending, in-progress, done)
   - Include a summary table: ID, Title, Status, Dependencies
   - Link to each task document

### Step 6: Report

Summarize what was done:
1. List all task documents created.
2. Show the task index table.
3. Provide execution instructions for both modes:
   - Interactive: `/model` to select small model, `Shift+Tab` to select
     the `implement` agent, then "Execute task NNNN".
   - Programmatic: `vibe -p "Read docs/tasks/NNNN-*.md and implement it
     exactly as specified" --agent implement --auto-approve`
4. State the recommended small model.
5. Remind the user to restart Vibe or run `/reload` if they created a new
   agent or model configuration.
