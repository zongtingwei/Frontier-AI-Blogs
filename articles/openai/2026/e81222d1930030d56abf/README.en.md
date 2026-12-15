# How Mozilla used GPT-6 Cyber to find 146 Firefox bugs

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-11

The post describes Mozilla's agentic vulnerability-hunting workflow built around GPT-6 Cyber: targets are selected via commit scanning, known-vulnerability pattern search, and file-level risk factors; each target is probed in an isolated VM where an agent forms hypotheses and validates them with Mozilla's fuzzing tools. Findings must pass deterministic checks (such as reproducible crashes) and are re-verified by a second agent. Per official reporting, the effort found about 146 bugs in roughly three weeks, 17 of them high-severity; 2026 discovery-and-fix counts were about 8x 2025's, and a variant scan over 198 targets based on a 2023 high-severity bug found 14 new bugs.

## Practical use

Shows the concrete design of an enterprise LLM vulnerability-hunting pipeline: target selection, dual-gate validation to cut false positives, engineer final review of patches, and iterating agent instructions using Bugzilla and code-review feedback—useful reference for building similar security workflows.

## Evidence and limitations

The data comes from Mozilla and OpenAI's own customer-case blog post; the 8x improvement and false-positive figures are company-reported without independent third-party verification. The lack of successful attacks at Pwn2Own is a competition outcome and cannot be directly attributed to this pipeline.

[Source](https://openai.com/business/customer-stories/mozilla-firefox-security)
