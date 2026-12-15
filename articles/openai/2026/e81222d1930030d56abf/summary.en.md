---
article_id: e81222d1930030d56abf
source_content_hash: 9c89c57da117d9c013b0b1db45d8cca0b015aa587422c140e76d53fd81536ff5
source_summary_hash: e6c3abb1676dc619f01a129e5d3797fac78fdee74519370d3cfac26836a47caa
generated_at: '2026-12-15T03:54:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: found 146 Firefox bugs in about three weeks, including 17 high-severity
  issues
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:55:28+00:00'
  input_hash: 1f73bbb093d8e029d9bfa47e066247d12508f0b556c399012637e92ac8085a17
---

# How Mozilla used GPT-6 Cyber to find 146 Firefox bugs

The post describes Mozilla's agentic vulnerability-hunting workflow built around GPT-6 Cyber: targets are selected via commit scanning, known-vulnerability pattern search, and file-level risk factors; each target is probed in an isolated VM where an agent forms hypotheses and validates them with Mozilla's fuzzing tools. Findings must pass deterministic checks (such as reproducible crashes) and are re-verified by a second agent. Per official reporting, the effort found about 146 bugs in roughly three weeks, 17 of them high-severity; 2026 discovery-and-fix counts were about 8x 2025's, and a variant scan over 198 targets based on a 2023 high-severity bug found 14 new bugs.

## Practical use

Shows the concrete design of an enterprise LLM vulnerability-hunting pipeline: target selection, dual-gate validation to cut false positives, engineer final review of patches, and iterating agent instructions using Bugzilla and code-review feedback—useful reference for building similar security workflows.

## Evidence and limitations

The data comes from Mozilla and OpenAI's own customer-case blog post; the 8x improvement and false-positive figures are company-reported without independent third-party verification. The lack of successful attacks at Pwn2Own is a competition outcome and cannot be directly attributed to this pipeline.

[Source](https://openai.com/business/customer-stories/mozilla-firefox-security)
