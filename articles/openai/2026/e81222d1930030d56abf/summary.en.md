---
article_id: e81222d1930030d56abf
source_content_hash: 9c89c57da117d9c013b0b1db45d8cca0b015aa587422c140e76d53fd81536ff5
source_summary_hash: 2eaf9d356dd4ba31fe03db7fa147171e284eb90741b2407f88e4b6aeb7cff727
generated_at: '2026-12-17T05:40:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 146 Firefox bugs in about three weeks, including 17 high-severity issues
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:46+00:00'
  input_hash: 0ce899500b89b6c99c3f8c507bcb3535f86901cf696ee8889624890edfb17889
---

# How Mozilla used GPT-6 Cyber to find 146 Firefox bugs

The blog describes how Mozilla built an agentic workflow with GPT-6 Cyber and found 146 Firefox vulnerabilities in roughly three weeks of live-code testing, 17 of them high-severity. The pipeline, orchestrated in Python via the Codex SDK, ran each target in an isolated VM, required findings to pass deterministic checks such as crash test cases, then had a second agent validate them and rate them against Mozilla's threat model before engineer review and patch submission. Mozilla also used GPT-6 Cyber for variant scanning: one run over 198 targets derived from a high-severity 2023 fixed bug found 14 new vulnerabilities, 3 of them high-severity.

## Practical use

Shows how to combine LLM agents with existing fuzzing tools, threat-model documentation, and dual-stage validation to cut false positives while producing reproducible test cases and patch suggestions; also useful as a reference for a feedback loop that continuously improves agent instructions using engineer input from Bugzilla, Slack, and code reviews.

## Evidence and limitations

The data is self-reported in a Mozilla-OpenAI customer case study, including claims that 2026 discoveries and fixes were roughly eight times 2025's, and has not been independently verified. Findings depend on Mozilla's toolchain and threat model, so conclusions do not necessarily transfer to other codebases; fix outcomes and Pwn2Own 2026 results are company-reported.

[Source](https://openai.com/business/customer-stories/mozilla-firefox-security)
