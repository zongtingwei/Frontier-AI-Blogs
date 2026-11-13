# Measuring LLMs' ability to develop exploits

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-22

The article evaluates models' ability to go from triggering a vulnerability to building full exploit chains using ExploitBench, ExploitGym, and an updated SCONE-bench. Anthropic reports that combining both test settings, Mythos Preview achieved arbitrary code execution on 21 of 41 V8 vulnerabilities and completed 157 tasks exploiting specified vulnerabilities in ExploitGym. In smart contract tests it successfully exploited all 12 test vulnerabilities with simulated gains of about $35 million; the authors argue for harder public evaluations and deployment safeguards.

## Practical use

Provides a layered approach to security capability evaluation, distinguishing vulnerability reproduction, exploit primitives, full code execution, and simulated asset loss, while specifying test frameworks and safeguard settings.

## Evidence and limitations

The software benchmarks use already-patched vulnerabilities; ExploitGym baselines disable security mitigations and each model used a different recommended framework. SCONE monetary figures are locally simulated gains, and timelines for capability diffusion are author predictions.

[Source](https://www.anthropic.com/research/exploit-evals)
