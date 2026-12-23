---
article_id: 55bc17d8de5da8b6b9da
source_content_hash: f0fd6c1a1c67f2c0ff8b0fc3a4042b78d1c1022f40de39c5b1d90715f86a7c42
source_summary_hash: 8c5a537f3d3d480cd384c3c43993ba23ff0788a8bc2696874d8e30f1f56177bd
generated_at: '2026-12-23T01:40:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑5.3‑Codex running via Codex CLI achieves a score of 71.0%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:42+00:00'
  input_hash: 730d1a7b162b3bff45ee7e986551d58de7da036dbf42e4b3be3b5e62c93d4da5
---

# Introducing EVMbench

OpenAI and Paradigm jointly launched EVMbench, a benchmark evaluating AI agents' ability to detect, patch, and exploit high-severity smart contract vulnerabilities in blockchain environments. It includes 117 vulnerabilities from 40 audits (mostly from open-source code audit competitions) plus scenarios from the Tempo blockchain security audit, covering Detect, Patch, and Exploit modes. Exploit mode runs in an isolated local Anvil environment where a Rust harness deterministically replays transactions with on-chain verification; results show GPT-5.3-Codex via Codex CLI scored 71.0% in exploit mode versus 33.3% for GPT-5, while detect and patch success rates remain below full coverage.

## Practical use

Developers and security researchers can reuse the open-source tasks, tools, and evaluation framework to gauge models' real smart contract security capabilities and integrate AI-assisted auditing into their workflows; the blog also describes applying to the Cybersecurity Grant Program for defenders.

## Evidence and limitations

The benchmark does not capture the full difficulty of real-world smart contract security: vulnerabilities come from Code4rena competitions, and widely deployed contracts may be harder to exploit. In detect mode it cannot determine whether extra reported issues are real bugs or false positives; exploit transactions are replayed sequentially without covering timing-sensitive behavior, the chain state is a clean local Anvil rather than a mainnet fork, and only single-chain environments are supported.

[Source](https://openai.com/index/introducing-evmbench)
