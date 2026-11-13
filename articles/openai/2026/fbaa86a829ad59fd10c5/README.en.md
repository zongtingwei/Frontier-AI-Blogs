# A thousand fewer paths to root

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-04

The article describes a pipeline for Linux kernel vulnerability discovery, dynamic validation, exploit assessment, and patch generation, with human researchers reviewing and reporting the final results. The company reports that one run analyzed 2,308 candidate findings, reproduced 1,724 vulnerabilities, and deduplicated across different patches to yield 948 local privilege escalation vulnerabilities, at an API cost of about $1.21 million. It emphasizes validating actual exploit paths, re-checking against the latest code, and iterating on patch generation rather than treating gaining root or blocking a single PoC as task completion.

## Practical use

Provides a full methodology from candidate findings to reproducible evidence, severity ranking, and human review, and discloses stage-by-stage costs, useful for defense teams planning automated auditing and validation resources.

## Evidence and limitations

The results are limited to the models, kernel versions, and test configurations used, and candidate patches are not the same as full upstream merges. The bounty valuations are hypothetical calculations rather than actual earnings, and the adapted kernelCTF environment removed one incompatible mitigation.

[Source](https://openai.com/index/a-thousand-fewer-paths-to-root)
