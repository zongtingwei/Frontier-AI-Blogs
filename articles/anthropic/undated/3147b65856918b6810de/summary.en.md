---
article_id: 3147b65856918b6810de
source_content_hash: 122050bae723a428a6e75d0b77857e193e19b21329cf2c01fe78bba757893cb8
source_summary_hash: c72ea3b5424f3789d9c8df5d40af383ecfe11fa6a78c48c52507635a35f70016
generated_at: '2026-11-13T10:52:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we found significant evidence of attention superposition, and additionally
  of cross-layer attention representations.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: bacf59831ad18e0ed1ea8952d50fee4bfebb178fb294ff8a780992f70932267e
---

# Progress on Attention

The article surveys interpretability work on attention: multi-token transcoders jointly learn what information moves and how, with experiments supporting attention superposition across heads, cross-layer representations, and conditional coupling of QK and OV. Restricting features to single heads worsens the sparsity-reconstruction tradeoff, and feature clustering showed no discrete OV dimension families; the team also explored QK diagonalization to explain how attention patterns form, but low-rank schemes still struggle to balance reconstruction quality and sparsity.

## Practical use

Provides a method comparison and research roadmap for attention circuit analysis, clarifying what MTC, attention-value SAEs, and output SAEs each reveal, and what questions current tools cannot yet answer.

## Evidence and limitations

This is a preliminary experimental update, with several results from an 18-layer model. MTC inherits the original model's attention patterns and cannot explain how they form; QK diagonalization difficulties could stem from architectural limits or training issues, with no conclusion yet.

[Source](https://transformer-circuits.pub/2025/attention-update/index.html)
