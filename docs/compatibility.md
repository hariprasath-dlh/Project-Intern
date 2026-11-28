# Compatibility

Project Intern uses the [Agent Skills specification](https://agentskills.io/specification), an instruction-only bundle with a single discoverable entry point. There is no dependence on one model, shell, operating system, package manager or MCP tool. Native client behavior, permissions, tool availability and organization settings still matter.

| Client / interface | Documentation-backed mechanism | Release runtime status |
|---|---|---|
| [OpenAI Codex](https://developers.openai.com/plugins/build/skills) | Skill directory / `$` invocation where supported | Not run |
| [Claude Code](https://code.claude.com/docs/en/skills) | User/project skills directory / slash command | Not run |
| [Cursor](https://cursor.com/docs/skills) | Agent Skills discovery and selection | Not run |
| [VS Code / GitHub Copilot](https://code.visualstudio.com/docs/agent-customization/agent-skills) | Personal/project skill discovery | Not run |
| [Gemini CLI](https://geminicli.com/docs/cli/creating-skills/) | User/project skill directories, activation | Not run |
| Other Agent Skills-compatible clients | Install complete bundle using supported mechanism | Not run |
| ChatGPT, Claude, Gemini, Grok chat | Attach/paste standalone Markdown, subject to attachment/context limits | Not run |

Documentation checked during package preparation on 2026-11-28. This table describes documented mechanisms, not a certification of Project Intern on those products. The release has not been installed into these runtime environments; no claim of universal compatibility is made. Client support and paths can change.

## Capability fallback

| Missing capability | Required behavior |
|---|---|
| Web research | State research limitation; use supplied evidence, ask for sources or constrained approval |
| Workspace read/write | Planning only; do not claim files created or changed |
| Shell/test runner | Mark affected checks NOT RUN; provide safe user-run commands |
| Browser/device | Mark UI runtime unverified; provide manual verification steps |
| Git authentication/remote | Preserve local work, report backup pending, do not invent a push |
| Deployment credentials/permission | Provide instructions; no live action or claim of success |
| Mandatory reference | Stop affected stage and request complete installation |

Critical missing checks prevent verified completion. Local global installs do not automatically propagate to cloud environments. Read [installation](installation.md) before using a new client.
