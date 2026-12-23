# Introducing EVMbench

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-18

OpenAI and Paradigm jointly launched EVMbench, a benchmark evaluating AI agents' ability to detect, patch, and exploit high-severity smart contract vulnerabilities in blockchain environments. It includes 117 vulnerabilities from 40 audits (mostly from open-source code audit competitions) plus scenarios from the Tempo blockchain security audit, covering Detect, Patch, and Exploit modes. Exploit mode runs in an isolated local Anvil environment where a Rust harness deterministically replays transactions with on-chain verification; results show GPT-5.3-Codex via Codex CLI scored 71.0% in exploit mode versus 33.3% for GPT-5, while detect and patch success rates remain below full coverage.

## Practical use

Developers and security researchers can reuse the open-source tasks, tools, and evaluation framework to gauge models' real smart contract security capabilities and integrate AI-assisted auditing into their workflows; the blog also describes applying to the Cybersecurity Grant Program for defenders.

## Evidence and limitations

The benchmark does not capture the full difficulty of real-world smart contract security: vulnerabilities come from Code4rena competitions, and widely deployed contracts may be harder to exploit. In detect mode it cannot determine whether extra reported issues are real bugs or false positives; exploit transactions are replayed sequentially without covering timing-sensitive behavior, the chain state is a clean local Anvil rather than a mainnet fork, and only single-chain environments are supported.

[Source](https://openai.com/index/introducing-evmbench)
