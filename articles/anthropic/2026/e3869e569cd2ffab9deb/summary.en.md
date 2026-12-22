---
article_id: e3869e569cd2ffab9deb
source_content_hash: fefcd44238a4ac127cff73b5c5aeb148c0dce5e3d9835dfd469db0191c34b8b6
source_summary_hash: 681677864c3a469f8e76b6a75b5ae03c685ea7397ff249c2e2a30fb9e7a669f2
generated_at: '2026-12-22T05:58:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Opus 5.6 can work for hours with little steering on complex jobs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:49+00:00'
  input_hash: 2dceeed00e65772594f904dc285e97b273a1110064118d28810be2c59bd68401
---

# Claude Opus 5.6 and Claude Sonnet 5.6

The official changelog announces Claude Opus 5.6 and Sonnet 5.6, with improvements over 5.5 in coding and professional work. Opus 5.6 can work for hours with little steering on complex tasks such as auditing large codebases or tracing root causes of failures, and shows better understanding of charts, diagrams, and 3D designs; Sonnet 5.6 targets everyday coding and high-frequency tasks like bug fixes, report writing, and form filling. Both models are available in the Claude app and Claude Code on paid plans, Sonnet 5.6 is available in the Claude app on the Free plan; Enterprise defaults to off and owners must enable it in Organization settings > Models, with defaults updating January 5 per current settings.

## Practical use

Developers can pick model IDs (claude-opus-5-6, claude-sonnet-5-6) and pricing (same as 5.5); enterprise users learn the models are off by default and how to enable them, easing migration and configuration.

## Evidence and limitations

This is an official release note; performance claims are vendor-stated without benchmark data. Platform behavior changes: structured output no longer guarantees schema matching, thinking summaries are no longer streamed, Sonnet 5.6's thinking is always on, and Opus 5.6's ZDR is limited to specific eligible enterprise customers.

[Source](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)
