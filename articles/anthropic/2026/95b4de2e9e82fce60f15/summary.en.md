---
article_id: 95b4de2e9e82fce60f15
source_content_hash: f556989e70dcca2050cb51fd85567e6f0a6d539a89e1d87a11fbaa7fdf1eef4c
source_summary_hash: e7d0551e6dc1d8d99676540e7b3708dd82b4b255856d98bdfe6259415baa2c70
generated_at: '2026-12-13T12:41:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude Opus 4.6 discovered 22 vulnerabilities over the course of two
  weeks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:11+00:00'
  input_hash: 5b7b696194943b905e9fe051ef1700d589d364a2a1aa3ff46cdcffa4cbee6c30
---

# Partnering with Mozilla to improve Firefox's security

Anthropic describes its partnership with Mozilla, in which Claude Opus 4.6 found 22 Firefox vulnerabilities over two weeks; Mozilla rated 14 as high severity, which the companies say represents nearly one-fifth of Firefox's fixed high-severity vulnerabilities in 2025. The team first had the model reproduce historical CVEs, then hunted new bugs in the current codebase, expanding from the JavaScript engine to other modules, scanning nearly 6,000 C++ files and filing 112 reports; most fixes shipped with Firefox 148. The post also reports exploitation experiments: at roughly $4,000 in API costs over hundreds of runs, the model succeeded in writing working exploits in only two cases, and only in test environments with security mechanisms like sandboxes removed.

## Practical use

It explains a workflow for LLM-driven vulnerability discovery in a real, large codebase: task-verifier self-checking, bulk submissions with minimal test cases, proof-of-concept and candidate-patch reporting, and defender–maintainer triage collaboration—useful for designing AI-assisted security audits and patch validation for one's own projects.

## Evidence and limitations

The data is self-reported by Anthropic and Mozilla; exploits worked only in test environments with sandboxes removed, so they do not demonstrate attack capability against real browsers. Historical CVE reproduction may be affected by training-data contamination, and the timeframes and severity ratings reflect the official reports from this collaboration period.

[Source](https://www.anthropic.com/news/mozilla-firefox-security)
