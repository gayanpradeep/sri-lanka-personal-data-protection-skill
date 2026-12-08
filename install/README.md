# Installing this skill into AI coding tools

This repo follows the Agent Skills layout: a folder with `SKILL.md` (YAML
frontmatter + instructions) plus supporting `references/` and `scripts/`.
The repo root *is* the skill — clone or copy the whole repo into whichever
tool's skills directory, minus this `install/` folder and `.git/`.

## Claude Code (verified)

Run one of the installer scripts from this `install/` folder:

```powershell
# Windows PowerShell — installs for the current user, all projects
.\install-claude-code.ps1

# Install into one specific project instead
.\install-claude-code.ps1 -Scope project -ProjectPath "E:\path\to\project"
```

```bash
# Git Bash / WSL / macOS / Linux
./install-claude-code.sh                      # user scope
./install-claude-code.sh project /path/to/repo  # project scope
```

This copies the repo (without `install/` and `.git/`) to:
- User scope: `~/.claude/skills/sri-lanka-personal-data-protection/`
- Project scope: `<project>/.claude/skills/sri-lanka-personal-data-protection/`

Re-run the script after pulling updates from the central repo to re-sync.

## Other tools (Codex, Cursor, Gemini CLI, GitHub Copilot, etc.)

Support for the Agent Skills format (a `SKILL.md`-based skill folder) is new
and evolving across vendors. As of this writing there is no single confirmed
directory convention shared by all of these tools, and it can change with
tool updates. Before relying on auto-loading in a given tool:

1. Check that tool's current documentation for "skills", "custom
   instructions", "project rules", or "custom agents/commands" support.
2. If it supports pointing at a folder or file, point it at this repo's
   `SKILL.md` (and `references/` for supporting detail).
3. If it has no first-class skill mechanism yet, paste the relevant parts
   of `SKILL.md` into its custom-instructions/rules mechanism (e.g.
   `.cursor/rules/`, a Codex `AGENTS.md`, or equivalent) as a fallback.

Re-check this list periodically — plan to update this file once a tool
publishes a stable skills directory convention, rather than guessing one.

## Keeping installs in sync

This repo is the single source of truth. After editing `SKILL.md`,
`references/`, or `scripts/` here and committing, re-run the relevant
install script(s) in every project/tool where the skill is installed.
