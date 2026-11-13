---
article_id: 29741e0c3c539d6a2765
source_content_hash: 5c7e12cae0c92c885a3a4b851a6346bfb84451eefdd8c242ce0496a4bad115dc
source_summary_hash: 38ea0cba23e97c2a1a0fcde58bfc0210751f5c726db3c5b1bd96bfdc7c364ba7
generated_at: '2026-11-13T10:41:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: in channels and with connectors that never touch protected health information
  (PHI).
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: fd202e313d2ef246fc8c68e932c7bb4b2b9aa78885e9c91cd3f20047537c7179
---

# How healthcare organizations use Claude Tag

The article describes three healthcare technology companies using Claude Tag in Slack workflows that never touch protected health information (PHI): Insight Health coordinates with another agent to investigate alerts and propose fixes, Tennr maintains a recruiting tool, and Medallion consolidates payer rules knowledge. Teams draw boundaries through channel authorizations, connector permissions, and expert review, and when production data is involved, a separate agent covered by a BAA masks PHI first. The cases report faster closure of key alerts and faster internal tool iteration, though code merging and rule oversight remain managed under each team's own processes.

## Practical use

Offers a concrete reference for healthcare institutions configuring agent permissions in non-clinical work, especially for comparing per-channel authorization, sensitive data isolation, publicly logged collaboration, and expert correction mechanisms.

## Evidence and limitations

Claude Tag was in beta at the time and not covered by Anthropic's BAA, so the cases cannot be extrapolated to directly handling PHI. The figure that 97% of alerts were closed without engineer intervention is company self-reported, does not mean fix code can be merged without review, and is not evidence of clinical effectiveness.

[Source](https://claude.com/resources/articles/how-healthcare-organizations-use-claude-tag)
