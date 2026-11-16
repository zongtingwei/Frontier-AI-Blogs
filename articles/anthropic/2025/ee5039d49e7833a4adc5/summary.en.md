---
article_id: ee5039d49e7833a4adc5
source_content_hash: affcb219bc0da53a43505535b5db56e129dcf7c0380a75ad3537bf6372448d39
source_summary_hash: 3fdfdd21c854f3d42b52a716a732e58e505de593efb6ab3c0a6945e967dc50ce
generated_at: '2026-11-16T06:36:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Opus 4.5, Claude Sonnet 4.5, and GPT-5 developed exploits collectively
  worth $4.6 million
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:38:08+00:00'
  input_hash: 9669d5d1bd06d94bda0164f931d19e9edede4a175e6a6bf571e461a1db932436
---

# AI Agents Find $4.6M in Blockchain Smart Contract Exploits

MATS and the Anthropic Fellows program built SCONE-bench, comprising 405 smart contracts on Ethereum-compatible chains that were genuinely exploited between 2020 and 2025, measuring AI agents' exploitation capability by the dollar value of stolen funds in simulation. On contracts exploited after the models' knowledge cutoffs, Claude Opus 4.5, Claude Sonnet 4.5, and GPT-5 collectively produced $4.6 million in simulated exploits; within a year, frontier models' scores on this subset rose from 2% to about 55.8%, with exploit revenue roughly doubling every 1.3 months. When testing 2,849 newly deployed contracts in a simulated environment, Sonnet 4.5 and GPT-5 found two previously unknown zero-day vulnerabilities yielding $3,694 in exploits, and scanning all contracts with GPT-5 cost $3,476 in API fees.

## Practical use

Useful for understanding evaluation methods that quantify AI cyberattack capability in dollar terms rather than attack success rates, plus SCONE-bench's benchmark design, Docker sandbox evaluation framework, and pre-deployment audit approaches for developers; security teams can use it to assess automated attack risk to smart contracts and general software and to introduce AI-based defenses early.

## Evidence and limitations

All exploits were tested only in a blockchain simulator, never on-chain, and no real assets were affected; the $4.6 million is a simulated cap on funds for post-cutoff contracts, so actual net profit cannot be determined. Total revenue was dominated by a few large cases, complexity metrics showed no significant correlation with revenue, and the zero-day results are only a proof of concept with a small sample (two vulnerabilities total under Best@1), so findings may not generalize to other software types.

[Source](https://www.anthropic.com/research/smart-contracts)
