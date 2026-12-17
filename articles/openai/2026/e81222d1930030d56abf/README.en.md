# How Mozilla used GPT-6 Cyber to find 146 Firefox bugs

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-11

The blog describes how Mozilla built an agentic workflow with GPT-6 Cyber and found 146 Firefox vulnerabilities in roughly three weeks of live-code testing, 17 of them high-severity. The pipeline, orchestrated in Python via the Codex SDK, ran each target in an isolated VM, required findings to pass deterministic checks such as crash test cases, then had a second agent validate them and rate them against Mozilla's threat model before engineer review and patch submission. Mozilla also used GPT-6 Cyber for variant scanning: one run over 198 targets derived from a high-severity 2023 fixed bug found 14 new vulnerabilities, 3 of them high-severity.

## Practical use

Shows how to combine LLM agents with existing fuzzing tools, threat-model documentation, and dual-stage validation to cut false positives while producing reproducible test cases and patch suggestions; also useful as a reference for a feedback loop that continuously improves agent instructions using engineer input from Bugzilla, Slack, and code reviews.

## Evidence and limitations

The data is self-reported in a Mozilla-OpenAI customer case study, including claims that 2026 discoveries and fixes were roughly eight times 2025's, and has not been independently verified. Findings depend on Mozilla's toolchain and threat model, so conclusions do not necessarily transfer to other codebases; fix outcomes and Pwn2Own 2026 results are company-reported.

[Source](https://openai.com/business/customer-stories/mozilla-firefox-security)
