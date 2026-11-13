# How Curative is building a national provider network with agents on Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-10

The article describes how Curative built Gwen, a contracting agent on Claude, to handle provider outreach, rate negotiation, and contract amendments, with other agents reviewing quotes and outgoing messages and non-standard items routed to human approval. The company reports about 23,000 contracts signed through Gwen, adding 2,000 to 2,400 per week, compared with 2,100 for all of 2025. Its lessons include isolating single tasks per run, adapting to the fax channel, keeping audit logs, and piloting first in scenarios that do not involve protected health information.

## Practical use

It is a reference for designing agents for long-cycle business processes, especially independent review, gradual delegation, communication checks, and improving the system based on historical run records.

## Evidence and limitations

Contract counts, efficiency, and dispute response times are all company self-reported, with no independent audit or controlled study. Faster replies do not mean disputes are resolved, and no improvements in care quality, patient outcomes, or overall costs are demonstrated.

[Source](https://claude.com/resources/articles/how-curative-is-building-a-national-provider-network-with-agents-on-claude)
