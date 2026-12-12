# How Mozilla used GPT-6 Cyber to find 146 Firefox bugs

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-11

Mozilla built an agentic workflow on the Codex SDK using Python wrappers, letting GPT-6 Cyber inspect Firefox code in virtual machines and validate bugs with Mozilla's own fuzzing tools, producing reproducible test cases and patch suggestions. In roughly three weeks of testing it found 146 bugs, 17 of them high severity, with a dual-agent verification gate to reduce false positives. Mozilla reports that in 2026 its security program found and fixed about 8x as many bugs as in 2025, and it fixed bugs reported by the OpenAI team before Pwn2Own 2026.

## Practical use

Shows how enterprises can embed a cyber model into existing security toolchains: target selection based on threat modeling and memory-safety risk factors, deterministic verification criteria, engineer review of patches, and iterative agent-instruction refinement via Bugzilla/Slack feedback—useful for designing automated vulnerability discovery pipelines.

## Evidence and limitations

The data comes from an OpenAI customer story and Mozilla self-reporting, reflecting a specific 2026 period; the 8x growth is attributed to the whole security program rather than a single model, and bug counts and false-positive rates lack independent audit. Pwn2Own results depend on multiple factors.

[Source](https://openai.com/business/customer-stories/mozilla-firefox-security)
