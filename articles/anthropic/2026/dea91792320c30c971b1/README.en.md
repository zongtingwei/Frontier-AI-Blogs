# Finding logic bugs without general-purpose bug oracles

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-02

An Anthropic team tested multiple LLM-based approaches for detecting logic bugs (software defects that violate program invariants) using a benchmark of 21 logic bugs drawn from historical fixes in SQLite, zstd, brotli, and image-png. In blind testing with no hints, agentic code review rediscovered 11/21 bugs and informal correctness proofs found 8, while LLM-assisted fuzzing and symbolic execution found zero. The team also applied these methods to find previously unknown bugs in Caliptra, macOS, the Rust compiler, and the eBPF verifier, including CVE-2026-11835, CVE-2026-43783, and CVE-2026-98041.

## Practical use

Security teams can adopt the two simple methods—agentic code review and informal correctness proofs—to review their own codebases before introducing specialized tooling. The benchmark and scoring approach (comparing behavior before and after the fix) can also be reused to evaluate bug-finding capability.

## Evidence and limitations

The evaluation uses historical bugs that some models may have memorized from training data; the blog mitigates this by comparing memorization rates with rediscovery rates but cannot fully rule it out. Findings outside the benchmark were validated by an LLM judge and deduplicated, with 127 bugs still in the reporting process, and all experiments targeted outdated code versions, reflecting model capabilities at the time rather than future performance.

[Source](https://www.anthropic.com/research/finding-logic-bugs)
