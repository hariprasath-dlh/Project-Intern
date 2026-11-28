# Installation and updates

## Prerequisites

Use a coding agent that supports Agent Skills, a writable workspace for implementation, and the tools/permissions required for your project. For the optional skills CLI, use Node.js/npm with `npx` available. For maintainer validation only, use Python 3.9+. The installed instruction package needs no additional runtime packages.

## Global installation with the skills CLI

Once the public repository contains the release package:

```bash
npx skills add hariprasath-dlh/Project-Intern --skill project-intern --global
```

This is the documented CLI syntax, not an installation executed against this release. Review the downloaded source and installer choices, choose your client(s), and confirm the requested scope. `--global` (or `-g`) requests user scope. The CLI is third-party software, not a required dependency of Project Intern. Consult its [command reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) and [documentation](https://www.skills.sh/docs/cli) for current options and telemetry settings. Do not blindly install unknown code. If using the CLI, you may opt out of its telemetry as documented.

## Manual installation

Clone or download the repository. Copy the entire directory `skills/project-intern/` (including references and assets) to a supported location. Examples from client documentation:

| Client | User-level destination | Project-level destination |
|---|---|---|
| Codex CLI | `~/.agents/skills/project-intern/` (older documented setups may use `~/.codex/skills/`) | `.agents/skills/project-intern/` |
| Claude Code | `~/.claude/skills/project-intern/` | `.claude/skills/project-intern/` |
| Cursor | `~/.cursor/skills/project-intern/` or `~/.agents/skills/project-intern/` | `.cursor/skills/project-intern/` |
| VS Code GitHub Copilot | `~/.copilot/skills/project-intern/` or `~/.agents/skills/project-intern/` | `.github/skills/project-intern/` |
| Gemini CLI | `~/.gemini/skills/project-intern/` or `~/.agents/skills/project-intern/` | `.gemini/skills/project-intern/` |

`~` denotes your home directory. Paths and feature availability may vary by version, organization policy and platform; consult current client docs linked in [compatibility](compatibility.md). Avoid duplicate installations with different versions. Start/reload a client session if the skill is not discovered.

For example, on macOS/Linux with Claude Code:

```bash
git clone https://github.com/hariprasath-dlh/Project-Intern.git
mkdir -p "$HOME/.claude/skills"
cp -R Project-Intern/skills/project-intern "$HOME/.claude/skills/"
```

Only use the copy command for a fresh install; if a directory already exists, inspect it and back up local modifications before updating. On Windows, copy the whole folder using File Explorer into the appropriate home-directory location. Ensure the final path ends in `project-intern/SKILL.md`, not a duplicated nested directory.

## Invoke and check

- Codex: select the skill from the skills interface or type `$project-intern` with the task.
- Claude Code: type `/project-intern` with the task.
- Cursor / VS Code Copilot: use the client's skill/slash selection interface where available, or explicitly request the discovered skill by name.
- Gemini CLI: use `/skills list` to confirm discovery, then ask to use `project-intern` for the task; activation depends on the client.

Open the **target project's** workspace, not the global skill folder. Ask the agent to explain the task and propose a plan before implementation. If a mandatory reference is missing, reinstall the complete directory; do not compensate with guessed rules.

## Chatbot setup

Attach the standalone [`CHATBOT_SKILL.md`](../CHATBOT_SKILL.md) to a new chat, or paste the text. A public repository link may work when browsing is available, but attaching the file is more reliable. State: “Read the entire attached Project Intern planning skill. Use it to research and plan my task, then provide the approved handover prompt.” No installer is required. Do not upload secrets or proprietary project material to unapproved services.

## Cloud and remote agents

Global installation applies to the environment where it was installed, not automatically to remote/cloud containers or every device. Use the client's documented remote setup mechanism or a project-scoped copy of the complete skill if permitted. Ensure it is available in the remote workspace and verify discovery before using it. Do not assume a local CLI install reaches Codex Cloud or Claude cloud sessions.

## Update, remove and troubleshoot

Review the changelog and source before updating. For CLI installs, use documented `skills` list/check/update commands if supported by the installed CLI version, or reinstall a reviewed version. For manual installs, replace the complete folder after backing up local changes. Regenerate the chatbot file only when maintaining the source repository; ordinary users download the matching release file. Check the handover contract/version before transferring work.

If not discovered, verify folder name, YAML frontmatter, client support, scope, permissions and restart requirements. If tools are unavailable, the agent must disclose the limitation and not claim work executed. Removing the installed skill does not remove target project files; preserve `PHASE.md` and `COMPLETED_FEATURES.md`.

## Publishing this package to the provided GitHub repository

The maintainer can extract the ZIP and open the `Project-Intern` folder in VS Code. Confirm the repository is the intended target and inspect staged content. For a new empty remote only:

```bash
git init -b main
git add README.md LICENSE CHANGELOG.md CONTRIBUTING.md CHATBOT_SKILL.md .gitignore skills docs tests tools
git diff --cached --stat
git diff --cached
git commit -m "feat: release Project Intern v1.0.0"
git remote add origin https://github.com/hariprasath-dlh/Project-Intern.git
git push -u origin main
```

If a Git repository or remote history already exists, clone/fetch and reconcile instead of reinitializing or force-pushing. Verify the remote contents after the push. The version tag `v1.0.0` and GitHub Release are optional maintainer actions after review; creating a ZIP does not publish them. Do not push secret files or unrelated content.
