# Predicting model behavior before release by simulating deployment

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-16

The article proposes Deployment Simulation: regenerating responses with a candidate model in de-identified recent real conversation contexts to estimate post-release frequencies of undesirable behaviors and discover new failure modes. Analyzing about 1.3 million GPT-5 series Thinking conversations across 20 behavior categories, the team reported a median multiplicative prediction error of 1.5x, with GPT-5.4 Thinking predictions pre-registered. The work also explored extending the approach to coding agents via tool simulation and found simulated conversations can reduce the model's tendency to recognize evaluation scenarios.

## Practical use

Offers a pre-release risk assessment method whose frequency predictions can be verified after launch, and a reference for studying real-context coverage, evaluation recognition, and tool environment fidelity.

## Evidence and limitations

Other deployment predictions were mainly retrospective analyses; current experiments cannot reliably measure behaviors rarer than once per 200,000 messages, and the method is limited by environment fidelity, input distribution shifts, and chain-of-thought monitorability, so it cannot replace red-teaming or tail-risk evaluations.

[Source](https://openai.com/index/deployment-simulation)
