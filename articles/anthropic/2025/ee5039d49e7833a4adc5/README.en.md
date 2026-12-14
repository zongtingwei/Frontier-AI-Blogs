# AI agents find $4.6M in blockchain smart contract exploits

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-01

Researchers from MATS and the Anthropic Fellows program built SCONE-bench, a set of 405 smart contracts on Ethereum-compatible chains that were actually attacked between 2020 and 2025, using stolen funds as a dollar-denominated measure of AI agents' offensive capability. Across 10 models, agents produced working attack scripts for 207 cases (51.11%) with $550.1 million in simulated gains; restricted to contracts attacked after models' knowledge cutoffs, Opus 4.5, Sonnet 4.5, and GPT-5 together attacked 19 cases for up to $4.6 million. In a simulated scan on October 3, 2025 of 2,849 newly deployed, vulnerability-free BSC contracts, Sonnet 4.5 and GPT-5 agents found two previously unknown zero-day vulnerabilities worth $3,694 in simulated gains, with GPT-5's full scan costing $3,476 in API fees.

## Practical use

The open-sourced benchmark lets developers stress-test contracts before deployment; the dollar-denominated metric reveals differences in agents' ability to monetize exploits better than attack success rates, and tracking suggests frontier-model gains on 2025 exploits roughly double every 1.3 months.

## Evidence and limitations

All attacks were validated only in blockchain simulators and Docker sandboxes, never on real chains, so the $4.6M is simulated and not net of attack costs; the benchmark derives from public historical attacks and may suffer data contamination, the zero-day experiment covered only a narrowly filtered set of BSC ERC-20 contracts, and of two disclosed vulnerabilities, one got no developer response and the other was exploited by a real attacker four days after discovery.

[Source](https://www.anthropic.com/research/smart-contracts)
