# Building a safe, effective sandbox to enable Codex on Windows

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-13

The article reviews the design of the Codex sandbox on Windows: earlier approaches used synthetic SIDs, write-restricted tokens, and ACLs to constrain file changes, but blocking network via proxy environment variables was easily bypassed. The final approach requires administrator privileges to initialize, creates separate online and offline accounts, restricts the offline account's outbound traffic with Windows Firewall, and launches restricted commands via a dedicated runner. The main program runs non-elevated, at the cost of more complex account, permission, and installation maintenance.

## Practical use

Provides a concrete case of combining OS permission mechanisms into an agent execution boundary, explaining why environment variables, per-program firewall rules, or ordinary app sandboxes are insufficient for open-ended development tasks.

## Evidence and limitations

It is an engineering account of the implementation at the time, with no independent security audit or attack-testing results; host ACLs still need modification, and initialization cost, read-permission coverage, and rule-adjustment complexity remain.

[Source](https://openai.com/index/building-codex-windows-sandbox)
