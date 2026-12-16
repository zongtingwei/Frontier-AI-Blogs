# How Mozilla used GPT-6 Cyber to find 146 Firefox bugs

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-11

A customer story describes how Mozilla built a multi-agent security testing pipeline around GPT-6 Cyber: Python wrappers around the Codex SDK handle orchestration, an agent in an independent VM per target proposes vulnerability hypotheses and validates them with Mozilla's own fuzzing tools, then a second agent reviews authenticity (e.g., whether crashes were caused by artificially altered code) and severity. In roughly three weeks of testing, 146 vulnerabilities were found, 17 of them high-severity; Mozilla also reports its 2026 security program found and fixed about 8x as many bugs as in 2025. A variant scan based on 198 high-severity bugs fixed in 2023 found 14 new vulnerabilities, 3 of them high-severity.

## Practical use

Shows how to build an agent-based vulnerability discovery workflow on top of existing security tooling (fuzzing, threat models, Bugzilla feedback), including dual verification gates to reduce false positives, deterministic crash testing, engineer review of patches, and iterating agent instructions using reviewer feedback.

## Evidence and limitations

The bug counts, the 8x improvement, and Pwn2Own performance are Mozilla's self-reported figures and claims from around October 2026, with no independent audit attached to the blog. The causal link between vulnerability discovery, fix speed, and actual security improvement is unverified.

[Source](https://openai.com/business/customer-stories/mozilla-firefox-security)
