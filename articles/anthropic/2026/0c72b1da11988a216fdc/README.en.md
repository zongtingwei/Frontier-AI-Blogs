# A new approach to agent security with Claude Managed Agents and NVIDIA

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-28

The article describes a layered security setup for Claude Managed Agents with NVIDIA OpenShell: orchestration, session state, and credentials sit outside the sandbox, while tool execution can be deployed in a company-controlled self-hosted environment. OpenShell enforces default-deny policies constraining file, network, and data access outside the agent, logs decisions, and uses a policy prover to confirm reachable scope under the rules. The article cites use at Clay and Rogo and notes Managed Agents were in public beta at the time.

## Practical use

Offers an architectural reference for enterprises separating an agent's control layer from its execution layer, deploying self-hosted sandboxes, and auditing least-privilege policies.

## Evidence and limitations

The orchestration loop still runs on Anthropic infrastructure, so self-hosted execution is not full-stack local running; policy reachability proofs do not guarantee the whole system is vulnerability-free, and no independent attack-and-defense testing results are provided.

[Source](https://claude.com/resources/articles/giving-companies-more-control-over-their-ai-agents-with-nvidia)
