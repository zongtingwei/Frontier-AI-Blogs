---
article_id: d6aa18c5f02ff355fee8
source_content_hash: c04b38021e98dbf830d9d2bd6c6844849348eef855a4e547988d67590125b398
source_summary_hash: 0f684c31e9e89cf71973251689fffa5ff6efe47525ea34ada3aab01552c75ffb
generated_at: '2026-12-19T06:37:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we will block research on pretraining, the first stage of building
  large language models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:47+00:00'
  input_hash: 24cf7b87425a8a8eb8a0e3575118eaf484b453cc841e1bcb3bdc439774dec3ad
---

# Expanding Our Safeguards on AI Research

Anthropic announced that starting with the next Opus model, it will block all users by default from LLM pretraining-related work (data, tokenizers, architecture, optimizers, scaling, across all model sizes). Blocked tasks automatically fall back to an earlier Claude model, with the block visible to users, who can continue on the older model. The company is also making training-level changes to released models to limit how much each new model improves on pretraining methods, AI architecture, and kernels research; these changes are part of the model itself rather than triggered per request, aiming to keep the model from substantially exceeding Claude Opus 5.5's capabilities in these areas. Stated rationales include preventing compute multipliers from spreading dangerous models, progress outpacing human control, and Chinese labs closing the gap. Internal evaluation showed Fable 5.2 with the changes was no worse on honesty (1,137 vs 1,118 Elo), with hallucination, general coding, and traditional ML score differences within noise. Internal research models are not subject to these limits; the company says it can implement safeguards on algorithms discovered there and slow down on demand as needed.

## Practical use

Helps users understand which LLM research tasks will be blocked and how the fallback mechanism works, and assesses the impact of upgrading to the new Opus model or Fable 5.2 on their ML and coding work. It also lays out the company's three arguments on algorithm-diffusion risk and its voluntary safety measures, including delaying pretraining by at least six weeks, a 14-day testing wait period, and external evaluator access.

## Evidence and limitations

Blocking will not be fully accurate and may catch legitimate research, especially work related to LLM training; most RL and kernels work is not currently blocked, but future models may expand scope. Internal evaluation scores are company-reported, and model behavior issues outside the changes (excessive caution, premature stopping) remain and have not been shown to be caused by the safeguards.

[Source](https://www.anthropic.com/news/expanding-safeguards-ai-research)
