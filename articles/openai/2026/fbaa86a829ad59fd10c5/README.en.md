# A Thousand Fewer Paths to Root

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-04

OpenAI's cyber team built a five-stage automated pipeline covering vulnerability discovery, dynamic validation, exploitability assessment, patch generation, and human review. In one run in mid-October 2026, it reproduced 1,724 vulnerabilities in the Linux kernel, producing 291 information-leak PoCs and 948 local privilege escalation (LPE) exploits at an API cost of about $1.21 million; under the kernelCTF environment it obtained 21 LPEs at a cost of about $33,000. The agents used at least 10 reportedly novel kernel exploitation techniques in the samples, and the vulnerability reports and patches have been submitted per Linux community guidance.

## Practical use

Details the pipeline's design, per-stage cost breakdowns (e.g., $316,000 for analyst stage, $776,000 for exploit development), and lessons learned, including reducing orchestration scaffolding as model capability improves, independently verifying exploits use the designated vulnerability, and rescanning previously audited code with each model generation.

## Evidence and limitations

All figures are OpenAI's self-reported experimental results on virtual machines in controlled research environments, with costs officially stated as upper bounds rather than optimized values; the hypothetical bounty valuation ($18.9M–$66.3M) is extrapolated from historical competition bounties, not actual income; patches still require maintainer review, and the pipeline produced false positives where agents obtained root via unintended vulnerabilities.

[Source](https://openai.com/index/a-thousand-fewer-paths-to-root)
