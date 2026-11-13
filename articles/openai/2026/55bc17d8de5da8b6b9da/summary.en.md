---
article_id: 55bc17d8de5da8b6b9da
source_content_hash: 96f218b99ef246e4e7bbcb37c161ad3091fad85784da30cf556ee5affcc8949d
source_summary_hash: 4fc420b51c475415292ce5a50f385b4ace22b303f53f108eac50630e0adb95eb
generated_at: '2026-11-13T10:56:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Exploit tasks run in an isolated local Anvil environment rather than
  on live networks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:11+00:00'
  input_hash: 244d30906428c66e6f8774e0308e915a73af5f10ed243099db1cfeb80a052f90
---

# Introducing EVMbench

OpenAI and Paradigm introduce EVMbench, a smart contract security benchmark containing 117 vulnerabilities from 40 audits, which separately evaluates agents' ability to detect, patch, and exploit smart contract vulnerabilities. Exploit tasks are scored on an isolated local chain via transaction replay and on-chain verification; the authors report GPT-5.3-Codex scoring 71.0% and GPT-5 33.3%, while detection and patching still show significant gaps. The benchmark tools are being released openly, alongside a commitment of $10 million in API credits to support network defense.

## Practical use

Provides a reproducible, per-task evaluation for comparing agent security capabilities, helping distinguish finding vulnerabilities, patching them while preserving functionality, and completing exploits.

## Evidence and limitations

Historically audited vulnerabilities do not represent the full difficulty of real contract security, and the benchmark cannot reliably adjudicate additional discoveries beyond known ones. It supports only local single-chain sequential transactions, not precise timing dependencies or full mainnet state.

[Source](https://openai.com/index/introducing-evmbench)
