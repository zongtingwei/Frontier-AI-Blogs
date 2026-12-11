---
article_id: 4009cd96dd7293702503
source_content_hash: 9f6cdaf071f409ac266cd58efefda49b3423ae0ebc034c0ac2347470ace9e56e
source_summary_hash: d8fae7a60975f6c0cd94d245465d8994acc4e329571b11978cdec6167df64b9c
generated_at: '2026-12-11T03:02:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a benchmark of 100 tasks that span map reconstruction, atomic model
  building
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:03:29+00:00'
  input_hash: 88843d5a9a4c45b246ec31a3750d200d3dd6ef620a9b4c3d903f2fa7b5619e89
---

# Reconstructing molecular structures with AI

The blog introduces CryoAnalysisBench, a benchmark of 100 tasks built jointly by OpenAI and Ligo Biosciences, covering density map reconstruction, atomic model building, local resolution improvement, and the full pipeline from raw movies to models. Without using specialized software like RELION or Coot, GPT-6.2 Astra wrote its own GPU-accelerated code and completed some dataset analyses within hours: apoferritin at 1.50 Å, beta-galactosidase at 1.76 Å, and 20S proteasome at 2.03 Å, with backbone Cα lDDT of at least 0.85 for over 80% of complexes.

## Practical use

Readers can learn the benchmark's task composition and scoring methodology plus concrete performance data for AI agents in cryo-EM analysis, useful for assessing such agents' reference capability in structural biology workflows and judging which higher-complexity samples still need expert handling.

## Evidence and limitations

The results are vendor-reported benchmark evaluations; the agent mainly achieved expert-level performance on relatively simple complexes, and in some failure cases early decision errors cascaded into later analysis, so reliability still needs improvement. The blog's conclusions are for reference only and do not represent a general replacement in real research settings.

[Source](https://openai.com/index/reconstructing-molecular-structures-with-ai)
