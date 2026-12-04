# Claude Managed Agents Adds Session Spending Limits

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-07

The announcement says a Claude Managed Agents session can have a hard spending budget calculated at list rates. When it is reached, the session pauses with the `budget_reached` stop reason instead of starting new model requests. A session can also have an advisor model at least as capable as the agent's own model, consulted by the primary thread during moments such as planning or final review; consultations are billed at the advisor's rates. The `inference_geo` setting selects where inference runs per agent or per session, and skills in a mounted repository's `.claude/skills` folder are discovered when the session starts.

## Practical use

These controls can limit budget exposure for long-running sessions, add advisor review at key stages, and manage inference location and repository-based skill configuration.

## Evidence and limitations

The announcement does not specify pause latency, supported regions, or how advisor capability is determined. The budget uses list rates and advisor consultations are billed separately, so the cap should not be interpreted as a single ceiling on every related cost.

[Source](https://claude.com/changelog/managed-agents-session-spend-limits)
