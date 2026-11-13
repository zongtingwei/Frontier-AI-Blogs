---
article_id: 47a1d2ef5447d4f7f008
source_content_hash: 408e98793b9e9ee0752b0fbb57288781a1a3a66ed4ae51c49678649e96e80059
source_summary_hash: a51a1240c12bcacc761fd0a1c6a82a4a6956c3aba268744d18754d86945a6f09
generated_at: '2026-11-13T10:46:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Every data point Lighthouse extracts needs different source documents,
  a different time window
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:04+00:00'
  input_hash: 11b1e0ff21052520d6d47edf88da5018c9d126e874befbdd6d1bb53ef7af352b
---

# How Carta Healthcare gets AI to reason like a clinical abstractor

The article describes how Carta Healthcare's Lighthouse platform uses Claude to convert medical records into registry data, focusing on organizing documents per field, time boundaries and evidence priority, with expert abstractors reviewing evidence and giving prompt feedback. The company reported that in a health system covering 14 hospitals, the platform processes over 22,000 surgical cases per year with 98–99 percent inter-rater agreement.

## Practical use

An engineering reference for medical data extraction: build context around the question, design fine-grained per-field evaluations, and keep evidence display and professional correction loops.

## Evidence and limitations

The 98–99 percent refers to company-reported inter-rater agreement, not independent ground-truth accuracy across all fields, and certainly not diagnostic accuracy or clinical efficacy. Results come from one specific deployment with limited evaluation methodology and no comparison data.

[Source](https://claude.com/resources/articles/carta-healthcare-clinical-abstractor)
