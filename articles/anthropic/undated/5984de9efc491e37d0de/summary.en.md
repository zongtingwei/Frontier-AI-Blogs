---
article_id: 5984de9efc491e37d0de
source_content_hash: ef0dd4c9ca4cb3ea847fe47bcceef7cebc480dcb8e6da29d001ae0ab9fba30cf
source_summary_hash: 1245fcf0ee86f6f1988f3199a2a04fa80cfdb7bfa6b80286878e4d96359a1a0f
generated_at: '2026-11-13T10:51:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Panther uses Claude predominantly for agentic tasks, focusing on interactive
  analysis, correlation, and resolution of security alerts.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:00+00:00'
  input_hash: a41415964f96cf4ee3b2dd8a50c8e583dfe44d049a8d32c6acbb2caae0c3964b
---

# Panther launches AI security teams can trust, powered by Claude in Amazon Bedrock

Panther integrates Claude in Amazon Bedrock into cloud security monitoring for alert correlation, automated triage, query writing, context summarization, and rule improvement suggestions. The platform uses Haiku or Claude 3.5 Sonnet depending on task complexity and emphasizes data isolation and access controls within the customer's AWS environment. Official case reports cite up to 70% less alert fatigue and up to 60% faster alert triage and response, reducing repetitive analyst work.

## Practical use

Provides a reference for security operations platform design: using environmental context to aid alert judgment, selecting models by task complexity, and building data isolation and integration with existing security tools into the architecture.

## Evidence and limitations

The benefit figures lack sample sizes, baselines, and specific measurement definitions, and cannot be used to infer missed-detection rates or defensive effectiveness; the privacy and single-tenant descriptions apply to the deployment described and should not be generalized as guarantees for all Bedrock deployments.

[Source](https://claude.com/customers/panther)
