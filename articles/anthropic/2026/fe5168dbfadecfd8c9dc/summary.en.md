---
article_id: fe5168dbfadecfd8c9dc
source_content_hash: 348ec60ca56fbe0379e42f0617f3b442ccb5275801694c34a21af19c027ca314
source_summary_hash: 5f271aa0e97f84d3b4cf6f6f845086137f5424d577e77ba0f30e42f86dcccafb
generated_at: '2026-11-13T10:56:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Every finding goes through a multi-stage verification process before
  it reaches an analyst.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:14+00:00'
  input_hash: 8896f3bf378e97a0c078f4025272cb54a6f8fe7ce2a70791a83025e4f77669c3
---

# Making frontier cybersecurity capabilities available to defenders

Anthropic introduced Claude Code Security, available in limited research preview for Enterprise and Team customers, with a free priority application path for open-source maintainers. The tool analyzes component relationships and data flows to find vulnerabilities, runs each finding through multi-stage verification, and reports severity, confidence, and patch suggestions, with all fixes requiring human approval. Anthropic also reported that its research team used Claude Opus 4.6 to find over 500 vulnerabilities in production open-source repositories.

## Practical use

Shows the workflow of AI-assisted code security review, helping teams evaluate how to integrate vulnerability discovery, result verification, prioritization, and human patch approval into development processes.

## Evidence and limitations

The 500+ vulnerabilities are a company-reported result still undergoing triage and responsible disclosure at the time. The article provides no full recall, false-positive rate, or controlled comparison, so it cannot guarantee scan coverage or fix correctness.

[Source](https://www.anthropic.com/news/claude-code-security)
