# Running auto mode in production

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-07

This post describes Claude Code's auto mode, where a classifier evaluates each agent action and blocks potentially harmful operations instead of requiring manual per-action approval. Anthropic's internal evaluation claims the classifier caught more dangerous actions than developers clicking through permission prompts, and that reducing session interruptions let Claude run 9x longer continuously. It documents three companies: Nuro uses it for overnight long-running research agents iterating on evaluation metrics; Gusto uses it for cross-repo and MCP ops tasks, reporting about 10% of sessions contain an interception; and Garner Health rolled it out company-wide to 550 people as a standardized SDLC process.

## Practical use

Shows typical production deployment patterns for auto mode, including blocking high-risk commands like recursive deletes, preventing sending messages on behalf of humans, managing MCP permissions via a proxy layer, and the traits of tasks suited to long-running agents (clear, quantifiable evaluation signals). Useful reference for planning enterprise agent permissions and telemetry.

## Evidence and limitations

Catch-rate and 9x-duration figures come from official internal evaluation and team self-reports, not independent verification; Gusto's 10% interception rate is based only on that team's session analysis since mid-May 2026. The cases reflect specific companies' configurations and task types, and results may not generalize.

[Source](https://claude.com/resources/articles/auto-mode-in-production)
