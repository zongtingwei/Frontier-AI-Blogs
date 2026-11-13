# Introducing EVMbench

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-18

OpenAI and Paradigm introduce EVMbench, a smart contract security benchmark containing 117 vulnerabilities from 40 audits, which separately evaluates agents' ability to detect, patch, and exploit smart contract vulnerabilities. Exploit tasks are scored on an isolated local chain via transaction replay and on-chain verification; the authors report GPT-5.3-Codex scoring 71.0% and GPT-5 33.3%, while detection and patching still show significant gaps. The benchmark tools are being released openly, alongside a commitment of $10 million in API credits to support network defense.

## Practical use

Provides a reproducible, per-task evaluation for comparing agent security capabilities, helping distinguish finding vulnerabilities, patching them while preserving functionality, and completing exploits.

## Evidence and limitations

Historically audited vulnerabilities do not represent the full difficulty of real contract security, and the benchmark cannot reliably adjudicate additional discoveries beyond known ones. It supports only local single-chain sequential transactions, not precise timing dependencies or full mainnet state.

[Source](https://openai.com/index/introducing-evmbench)
