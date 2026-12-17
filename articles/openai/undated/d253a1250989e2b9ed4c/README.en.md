# Long Lake ships specialized agents in a day with the Agents API

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Long Lake built a managed agent solution within its Nexus platform, using the OpenAI Agents API to drive a Codex harness while keeping execution and orchestration on its own infrastructure. Engineers define a new agent with a few dozen lines of configuration code and inherit a full production stack including streaming, webhooks, prewarmed sessions, and isolated execution environments, going from idea to production in under a day. The company reports that migrating one agent to the Agents API architecture reduced error rates by roughly 25% and p95 latency by 20%.

## Practical use

Shows how to quickly build specialized agents for multiple industries using a managed harness plus configuration, and illustrates the trade-off of combining managed infrastructure with self-controlled execution.

## Evidence and limitations

The figures are Long Lake's self-reported results from a single use case, limited to its scenarios serving 40 service-based enterprises; the 25% and 20% improvements reflect one agent's before-and-after comparison and may not generalize.

[Source](https://openai.com/business/customer-stories/long-lake-agents-api)
