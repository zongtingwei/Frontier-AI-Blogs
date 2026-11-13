---
article_id: 33ff9177ca69de68580e
source_content_hash: b0ad32eed0e7a2bc643c85bdec7527679ce8070377a16b65c26baf5ea5e3daab
source_summary_hash: 96e4e2a6c8aeac02d6327ec4400617c9b4088f2559ccba9bc39b48345a11192b
generated_at: '2026-11-13T10:55:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Around 50 agents worked autonomously and in parallel to scan the systems
  for security vulnerabilities
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 5458e0a81208d5a1ab668624ea524b9bb40c23e3dabb71e23c53756d2db0533c
---

# Government of Alberta uses Claude to find and fix cybersecurity vulnerabilities across government systems

The Government of Alberta used Claude Code, Opus, and Sonnet to review government systems; per Anthropic's official case study, about 50 parallel agents assessed 466 million lines of code in 20 hours. The workflow first flags issues with a rules engine, then models review and pinpoint files and line numbers; fixes, added tests, and some legacy system rebuilds went live only after engineer review and approval. The team also set up a continuous security review agent, while consolidating 185 legacy apps into 16 reusable ones remains a later plan.

## Practical use

Offers a process reference for governing large legacy systems: combining rule-based screening with model review, locating findings, adding tests before fixes, and keeping human release approval.

## Evidence and limitations

The scan scale and timing come from the case study, and the claim that traditional methods would take about 6.5 years is a team estimate. The article gives no vulnerability counts, false positive/negative rates, or independent verification, and completing a scan does not mean all security issues are resolved.

[Source](https://www.anthropic.com/news/alberta-government-claude-cybersecurity)
