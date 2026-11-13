# How healthcare organizations use Claude Tag

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-14

The article describes three healthcare technology companies using Claude Tag in Slack workflows that never touch protected health information (PHI): Insight Health coordinates with another agent to investigate alerts and propose fixes, Tennr maintains a recruiting tool, and Medallion consolidates payer rules knowledge. Teams draw boundaries through channel authorizations, connector permissions, and expert review, and when production data is involved, a separate agent covered by a BAA masks PHI first. The cases report faster closure of key alerts and faster internal tool iteration, though code merging and rule oversight remain managed under each team's own processes.

## Practical use

Offers a concrete reference for healthcare institutions configuring agent permissions in non-clinical work, especially for comparing per-channel authorization, sensitive data isolation, publicly logged collaboration, and expert correction mechanisms.

## Evidence and limitations

Claude Tag was in beta at the time and not covered by Anthropic's BAA, so the cases cannot be extrapolated to directly handling PHI. The figure that 97% of alerts were closed without engineer intervention is company self-reported, does not mean fix code can be merged without review, and is not evidence of clinical effectiveness.

[Source](https://claude.com/resources/articles/how-healthcare-organizations-use-claude-tag)
