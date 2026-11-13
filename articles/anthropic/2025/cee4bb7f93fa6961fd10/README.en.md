# Beyond permission prompts: making Claude Code more secure and autonomous

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-20

The article introduces Claude Code's sandboxed Bash tool and cloud-isolated sessions, which use combined filesystem and network boundaries to let agents act autonomously within limits, reporting an 84% reduction in permission prompts in internal usage. The local approach uses OS isolation mechanisms and domain proxies to constrain commands and subprocesses, while the cloud approach keeps sensitive Git credentials outside the sandbox, with the agent validating restricted credentials and target branches before forwarding requests.

## Practical use

Serves as a design reference for permission boundaries in coding agents, particularly combining file modification and network restrictions, and separating real service credentials from execution environments.

## Evidence and limitations

The 84% figure is an official internal-usage result, with no sample size or test conditions given; the runtime was a research preview at the time, and the security descriptions do not amount to independent verification or guarantees against all attacks.

[Source](https://www.anthropic.com/research/claude-code-sandboxing)
