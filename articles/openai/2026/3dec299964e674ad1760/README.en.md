# Designing AI agents to resist prompt injection

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-11

The article frames real-world prompt injection as social-engineering-like manipulation: attackers use external content to induce agents into actions the user did not request, so defenses must both detect attacks and constrain the impact of successful ones. OpenAI describes combining safety training, source and dangerous-action analysis, and a Safe Url mechanism that confirms or blocks potential exfiltration of sensitive information. It also explains the roles of sandboxing and communication checks and recommends designing agent systems with permissions like those of a human in an equivalent role.

## Practical use

Gives architecture guidance for browsing, email, and tool-calling agents: map connections between untrusted inputs and dangerous operations, and place independent controls at information-exfiltration and high-impact actions.

## Evidence and limitations

The article gives no overall defense success rate; the 50% success rate in the email case corresponds to a specific historical attack and prompt and does not represent general risk. The authors also do not claim input filtering or Safe Url fully eliminates prompt injection.

[Source](https://openai.com/index/designing-agents-to-resist-prompt-injection)
