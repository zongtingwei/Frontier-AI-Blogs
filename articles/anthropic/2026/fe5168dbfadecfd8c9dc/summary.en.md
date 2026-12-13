---
article_id: fe5168dbfadecfd8c9dc
source_content_hash: b31e4cf9796b324edc836fc6979b83c225a8f7ea30b79798c37e05ee0baf2463
source_summary_hash: ecf2fb744817e951d31d30bfd8cb9af558635f50137ac9901070e8b405de619f
generated_at: '2026-12-13T12:41:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It scans codebases for security vulnerabilities and suggests targeted
  software patches for human review
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:07+00:00'
  input_hash: a6f20dc500fb52cac25d0249be5f68aa80a3f06b30b737bdba728681bdbf20d1
---

# Making frontier cybersecurity capabilities available to defenders

Anthropic introduces Claude Code Security, a security scanning feature integrated into web-based Claude Code, now available in limited research preview to Enterprise and Team customers, with open-source maintainers able to apply for accelerated access. Unlike static analysis based on known patterns, it mimics how a security researcher works, understanding code interactions and data flows to find complex vulnerabilities such as business logic flaws and access control issues. Each finding passes multi-stage self-verification to filter false positives and comes with severity and confidence scores plus suggested patches, which require manual developer approval before fixes are applied.

## Practical use

Readers can learn how the tool differs from traditional rule-based static analysis, its multi-stage verification process, and its human approval mechanism; security teams can use this to assess its ability to find complex vulnerabilities, and open-source maintainers can apply for free accelerated access.

## Evidence and limitations

The feature is in limited research preview and restricted to Enterprise and Team customers. Anthropic reports that a team using Claude Opus 4.6 found over 500 vulnerabilities in production open-source codebases, but those vulnerabilities are still being triaged and responsibly disclosed; the tool's self-reported false-positive filtering has not been independently verified.

[Source](https://www.anthropic.com/news/claude-code-security)
