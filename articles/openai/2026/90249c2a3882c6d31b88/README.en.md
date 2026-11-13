# Disrupting a coordinated model-distillation campaign

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-30

OpenAI reported detecting and disrupting a campaign that manipulated model interactions to extract protected internal reasoning, noting there was no cryptographic breaking, database intrusion, or direct access to stored user conversations. From July 24-25 it observed 16,000 relevant requests from over 4,000 users, then identified and blocked related activity involving more than 15,000 users. Responses included account actions, fixing reasoning-replay paths, stronger output detection, and partner collaboration; OpenAI attributed the core cluster to individuals associated with Moonshot AI.

## Practical use

Outlines security governance priorities for model providers: protecting internal reasoning, guarding against cross-session replay, detecting anomalous accounts, and coordinating on third-party deployments.

## Evidence and limitations

The scale and attribution rest on OpenAI's investigation statements; full forensic materials are not published. OpenAI itself could not confirm all activity came from a single actor, and investigation and defenses are ongoing.

[Source](https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign)
