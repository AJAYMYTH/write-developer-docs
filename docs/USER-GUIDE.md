# User guide

## 1. Before installation

This repository contains a reusable instruction set for AI coding agents, not a standalone application or model. Use an agent that can load Agent Skills or read files from your workspace. Give the agent access only to the project and tools it needs. Python 3.9 or later is optional for the static HTML checker. Git is required for the manual clone commands.

## 2. Install

### With the Skills CLI

Run the following command from your project's root with Node.js and npm installed:

```bash
npx skills add AJAYMYTH/write-developer-docs
```

Inspect the selection prompt and choose your agent and installation scope. If the tool offers a choice, select `write-developer-docs`. Project scope is useful when everyone on a team shares the repo. Global scope makes the skill available to your own projects. Review the files and permissions before accepting installation.

### Manual project installation

Choose the path supported by your agent. Run only the commands for the agent you use, from the root of your project. Do not overwrite an installed skill with uncommitted changes.

**Codex**

```bash
mkdir -p .agents/skills
git clone https://github.com/AJAYMYTH/write-developer-docs.git .agents/skills/write-developer-docs
```

Use `$write-developer-docs` in Codex. For a personal installation, use `$HOME/.agents/skills/write-developer-docs` as the clone destination.

**Claude Code**

```bash
mkdir -p .claude/skills
git clone https://github.com/AJAYMYTH/write-developer-docs.git .claude/skills/write-developer-docs
```

Use `/write-developer-docs` in Claude Code. For a personal installation, use `$HOME/.claude/skills/write-developer-docs`.

**Antigravity, Cursor, Gemini CLI, and other tools**

Use the Skills CLI when it provides your agent as an installation target. Otherwise follow the agent's documented skill discovery location. Copy the entire skill directory named `write-developer-docs`, including `SKILL.md`, `references/`, and `scripts/`. Support for automatic invocation and local scripts depends on the client.

Alternatively, give the agent the full path to the cloned folder's `SKILL.md` and ask it to read the relevant references manually. This works when the agent can read local files even without native skill discovery.

For agent-specific behavior, consult [Codex skills](https://learn.chatgpt.com/docs/build-skills), [Claude Code skills](https://code.claude.com/docs/en/skills), [Skills CLI](https://skills.sh/docs/cli), and the [Agent Skills specification](https://agentskills.io/specification).

## 3. Confirm the skill is loaded

Use your agent's skill selector or explicitly invoke the skill. Ask it to describe the available page types and the checks it will run for your project. It should distinguish source evidence from assumptions and use the optional OSSIES profile only for OSSIES.

If a skill does not appear, confirm the directory name, required `SKILL.md`, active workspace and the agent's discovery rules. Reopen the session if the client's docs require it. A user of a chat-only agent can provide the required files directly.

## 4. Provide a task

A good request includes:

- Target repository, docs directory, and release or branch.
- Audience, starting state, and intended result.
- Page types or scope and desired format.
- Source of truth, constraints and permitted test environment.
- Whether the agent should plan, draft, edit, audit, or publish.

Ask for source-derived instructions. Ask the agent to record uncertainty, verify commands, avoid live side effects, and keep sensitive material out of public docs. Publishing should be a separate explicitly authorized step.

### Build a documentation section

Ask the agent to inventory the current routes, identify reader questions, prioritize missing pages, explain any design decision, implement the requested pages and update navigation, search, and cross-links. Have it run the build and review both direct entry and search paths.

### Write a feature page

Ask for the purpose, eligibility, actor, entry point, state before and after, exact choices, concrete example, limitations and recovery. Use separate pages for exhaustive API details where needed.

### Document OSSIES

Give the agent authorized access to the current OSSIES code and docs sources. Ask it to use the OSSIES profile as a starting point, verify feature availability, preserve the existing design system, and use the correct public application destinations. Treat the profile's sample as illustrative.

See [example prompts](EXAMPLES.md) for more tasks.

## 5. Validate output

Use the project's documentation build, type checks, example tests and link checks. For a static HTML build, run the skill's optional checker using its actual installed path:

```bash
python3 .agents/skills/write-developer-docs/scripts/check_site.py dist
```

Adjust the installed path and build directory for your setup. Add `--origin https://docs.example.com` to check absolute same-origin links. Add `--base /docs/` if the built directory is served under that URL prefix.

Fix reported errors. Review warnings in a preview. Check mobile navigation, direct links, access conditions, search, code copying, instructions, and at least one recoverable failure. The checker cannot validate JavaScript routes, external links, live product behavior, authentication or accessibility compliance.

## 6. Update, customize or remove

To update a manually cloned installation, open its directory, review local changes with `git status` and fetch changes using `git pull --ff-only`. For an installer-managed skill, use the installer's documented update command. Review changes before using them.

To customize, fork this project or maintain a project-specific copy. Add context in a separate reference file and link it from the main skill only when necessary. Keep project secrets, credentials, private source, and unpublished operational details out of public forks.

To remove a manual installation, move the selected skill folder outside the discovered skill directory, retaining any changes you want to keep. For installer-managed skills, use the installer's documented removal flow. Removing the skill does not remove documentation already produced.

## 7. Report a problem

Open an issue in this repository with the agent and version, task description, expected behavior, actual result and a minimal non-sensitive example. Use the contribution and security guides for proposed changes or security concerns.
