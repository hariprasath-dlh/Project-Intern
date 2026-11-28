# Official references and design rationale

Reviewed on 2026-11-28. These references informed the package structure and authoring approach; the engineering workflow itself is original and based on the agreed product requirements. The package does not copy vendor skills or require their services.

| Source | Design decision |
|---|---|
| [Agent Skills specification](https://agentskills.io/specification) | Required YAML fields, matching directory name, optional metadata, references/assets and progressive disclosure |
| [Anthropic: Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) | Concise entry point, focused references, explicit triggers, workflows and concrete evaluations |
| [Anthropic: Claude Code skills](https://code.claude.com/docs/en/skills) | Personal/project skill locations, slash invocation and remote-session distinction |
| [OpenAI: Build skills](https://developers.openai.com/plugins/build/skills) | Clear activation descriptions, instruction priority and testing the workflow |
| [OpenAI: Systematic skill evaluations](https://developers.openai.com/blog/eval-skills) | Separate scenario-based behavior tests from static package verification |
| [OpenAI: CLI installation](https://developers.openai.com/api/reference/cli) | Documented user-scope/manual Agent Skills directory examples |
| [Microsoft: Azure Agent Skills](https://learn.microsoft.com/en-us/training/support/agent-skills) | Portability and copying complete skill directories, not just the entry file |
| [Microsoft: VS Code Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills) | Documented personal and workspace discovery paths |
| [Cursor: Agent Skills](https://cursor.com/docs/skills) | Skill discovery and user/project scopes |
| [Google: Creating Agent Skills](https://geminicli.com/docs/cli/creating-skills/) | User/project skill locations and discovery |
| [Skills CLI command reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) | Optional global installation using the repository and selected skill |
| [Skills CLI documentation](https://www.skills.sh/docs/cli) | Installer usage and telemetry opt-out guidance |

Implementation choices: retain one discoverable skill, keep essential safeguards in the entry point, load only relevant specialist references, maintain a generated standalone chatbot companion, and include portable scenario tests. No vendor-specific frontmatter, mandatory tool pre-approval, package install hook, network script or runtime dependency is required.

These sources support structure and installation guidance, not claims that this particular skill has passed live client evaluations. Consult current documentation for changed features, commands and paths.
