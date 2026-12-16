---
article_id: e81222d1930030d56abf
source_content_hash: 7826ba1851c08fb632c22c666b3c90bd9ad1f25614ebed0120d6a292525bbbf1
source_summary_hash: 775162cf0fe11df3d54820edcec89f5ffa278b2c6a914aa7f6de6715fd9a35c0
generated_at: '2026-12-16T03:46:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: found 146 Firefox bugs in about three weeks, including 17 high-severity
  issues
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:19+00:00'
  input_hash: 05c99b0e80ae0280d59c6f44c46c3bee3425927caf78be0eb4c6ffa4db354178
---

# How Mozilla used GPT-6 Cyber to find 146 Firefox bugs

A customer story describes how Mozilla built a multi-agent security testing pipeline around GPT-6 Cyber: Python wrappers around the Codex SDK handle orchestration, an agent in an independent VM per target proposes vulnerability hypotheses and validates them with Mozilla's own fuzzing tools, then a second agent reviews authenticity (e.g., whether crashes were caused by artificially altered code) and severity. In roughly three weeks of testing, 146 vulnerabilities were found, 17 of them high-severity; Mozilla also reports its 2026 security program found and fixed about 8x as many bugs as in 2025. A variant scan based on 198 high-severity bugs fixed in 2023 found 14 new vulnerabilities, 3 of them high-severity.

## Practical use

Shows how to build an agent-based vulnerability discovery workflow on top of existing security tooling (fuzzing, threat models, Bugzilla feedback), including dual verification gates to reduce false positives, deterministic crash testing, engineer review of patches, and iterating agent instructions using reviewer feedback.

## Evidence and limitations

The bug counts, the 8x improvement, and Pwn2Own performance are Mozilla's self-reported figures and claims from around October 2026, with no independent audit attached to the blog. The causal link between vulnerability discovery, fix speed, and actual security improvement is unverified.

[Source](https://openai.com/business/customer-stories/mozilla-firefox-security)
