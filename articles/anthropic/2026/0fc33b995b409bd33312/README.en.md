# Measuring LLMs' ability to develop exploits

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-22

Anthropic evaluated Claude Mythos Preview's ability to build end-to-end exploits using three benchmarks: ExploitBench (41 patched V8 vulnerabilities, decomposing exploit development into 16 capabilities across 5 tiers), ExploitGym (898 OSS-Fuzz, V8, and Linux kernel vulnerabilities), and the smart-contract exploit benchmark SCONE-bench. The company reports Mythos Preview led all tested models, achieving arbitrary code execution on 21 of 41 CVEs in ExploitBench and simulated theft of about $35 million in SCONE-bench. The authors argue such capabilities will commoditize as models spread and call for more high-quality public benchmarks.

## Practical use

Shows how LLM exploit-development capability is quantitatively evaluated and how benchmarks are designed (capability tiering, programmatic verification, anti-cheating measures); security teams can use these public benchmarks to assess model risk, and researchers can reproduce tests via the open-source SCONE-bench.

## Evidence and limitations

Results are Anthropic-reported, partially verified by benchmark authors but still self-reported by a company; all tests ran in local or controlled environments on already-patched vulnerabilities and do not represent real-world attack success rates. SCONE-bench gains were converted to simulated dollar amounts at historical exchange rates, and Mythos Preview is a restricted-release model (Project Glasswing), not generally available.

[Source](https://www.anthropic.com/research/exploit-evals)
