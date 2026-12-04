---
article_id: 8b3b031eadd3b4524699
source_content_hash: d0ef02f753d2af2081522c14abacdc672401252166929f1db157bcbf26cd8033
source_summary_hash: 4d58eac919643cc50fd914817eceecd545eee5afa9fcd1181d1bf8a8ad316931
generated_at: '2026-12-04T12:17:24+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: each time Anthropic personnel read your retained Messages API
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:25+00:00'
  input_hash: 3593708a846fcf1bab82deba2d3fc7cee00ff18620014ffc7f950ab7fe2c506c
---

# Access Transparency Adds Personnel Access Records

The changelog says Access Transparency added an `anthropic_access` event to the Compliance API Activity Feed whenever Anthropic personnel read retained Messages API or Claude Code content, showing when, which department, and why. Events arrived within two business days and covered human access rather than automated processing; it was available to eligible customers on the Claude API and Claude Platform on AWS, with an Anthropic account representative able to set up a request.

## Practical use

This supports auditing human access to retained content by time, department, and reason.

## Evidence and limitations

It covers only human reads of retained content, may take up to two business days for events to arrive, excludes automated processing, and requires both customer eligibility and setup through an account representative.

[Source](https://claude.com/changelog/access-transparency)
