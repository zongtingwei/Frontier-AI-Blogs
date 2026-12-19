# Introducing GPT-6 Cyber: Advancing the frontier of aligned cybersecurity agents

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-05

The post introduces GPT-6 Cyber, a security research model positioned to find and verify vulnerabilities within authorized scope. It scores 48.5% on ExploitGym versus 32.1% for GPT-5.6 Cyber (a reported 51% relative improvement), and in alignment evaluations declines to attack out-of-scope services 99.93% of the time without a deployment prompt and 100% with one. Reported applications include developing 948 Linux privilege escalation exploits and finding 81 previously unknown high-severity vulnerabilities in Firefox, with Mozilla having shipped fixes for some; the post also describes the Daybreak Red/Blue access system, misuse monitoring, and critical infrastructure safeguards, and rates the model Critical under the Preparedness Framework.

## Practical use

Provides concrete figures on exploit development, web pentesting (RemoteExploitBench, 40.3% recall on a web benchmark), and alignment evaluations, plus security team use cases and access request instructions.

## Evidence and limitations

All scores, vulnerability counts, and the rating are OpenAI self-reported and tested in controlled environments; the critical infrastructure assessment with Dragos is based on Dragos's report, with full results in the system card. Real-world production results may vary by environment.

[Source](https://openai.com/index/introducing-gpt-6-cyber)
