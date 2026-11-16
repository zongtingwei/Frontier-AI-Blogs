# AI Agents Find $4.6M in Blockchain Smart Contract Exploits

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-01

MATS and the Anthropic Fellows program built SCONE-bench, comprising 405 smart contracts on Ethereum-compatible chains that were genuinely exploited between 2020 and 2025, measuring AI agents' exploitation capability by the dollar value of stolen funds in simulation. On contracts exploited after the models' knowledge cutoffs, Claude Opus 4.5, Claude Sonnet 4.5, and GPT-5 collectively produced $4.6 million in simulated exploits; within a year, frontier models' scores on this subset rose from 2% to about 55.8%, with exploit revenue roughly doubling every 1.3 months. When testing 2,849 newly deployed contracts in a simulated environment, Sonnet 4.5 and GPT-5 found two previously unknown zero-day vulnerabilities yielding $3,694 in exploits, and scanning all contracts with GPT-5 cost $3,476 in API fees.

## Practical use

Useful for understanding evaluation methods that quantify AI cyberattack capability in dollar terms rather than attack success rates, plus SCONE-bench's benchmark design, Docker sandbox evaluation framework, and pre-deployment audit approaches for developers; security teams can use it to assess automated attack risk to smart contracts and general software and to introduce AI-based defenses early.

## Evidence and limitations

All exploits were tested only in a blockchain simulator, never on-chain, and no real assets were affected; the $4.6 million is a simulated cap on funds for post-cutoff contracts, so actual net profit cannot be determined. Total revenue was dominated by a few large cases, complexity metrics showed no significant correlation with revenue, and the zero-day results are only a proof of concept with a small sample (two vulnerabilities total under Best@1), so findings may not generalize to other software types.

[Source](https://www.anthropic.com/research/smart-contracts)
