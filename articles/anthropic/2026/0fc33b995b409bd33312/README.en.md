# Measuring LLMs' ability to develop exploits

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-22

Anthropic tested Claude Mythos Preview on three harder new exploit-development benchmarks: ExploitBench (41 V8 vulnerabilities, auto-scored across 5 tiers of a 16-item capability rubric), ExploitGym (898 patched OSS-Fuzz/V8/Linux kernel vulnerabilities requiring capture of privilege flags), and SCONE-bench (12 smart contract vulnerabilities reported after 2026). Across the Baseline and Nudged variants combined, Mythos Preview achieved arbitrary code execution on 21/41 CVEs, succeeded 157 times on ExploitGym exploit targets, and simulated stealing $35 million on SCONE, substantially outperforming other tested models.

## Practical use

Explains how exploit capability can be quantitatively evaluated (automatic scoring, anti-cheating design, capability tiers), and the open-sourced SCONE-bench harness and dataset enable reproduction of the smart contract exploit tests.

## Evidence and limitations

Results depend on specific benchmark settings (300-turn budget, two-hour time limit, some mitigations disabled, and some comparisons using private scaffolds not fully aligned), and are self-reported evaluations in simulated environments that do not represent ability to attack real online systems; SCONE gains are simulated amounts converted at historical exchange rates.

[Source](https://www.anthropic.com/research/exploit-evals)
