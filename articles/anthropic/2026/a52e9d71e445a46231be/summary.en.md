---
article_id: a52e9d71e445a46231be
source_content_hash: 34583ffe5027c692e4785e3c4ce078a8d4153ef236ed0c875291a6731642006d
source_summary_hash: faca7d14b2f9cd4c59ad6713502c453fabdd031ba214d6c869f1581423e5740a
generated_at: '2026-12-14T12:41:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude (Mythos Preview and Opus 4.8) designed protein binders against
  15 targets, and succeeded against 14 of them.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:14+00:00'
  input_hash: 3622cd0dfaf141f26dcaa4d1575de589408189c8204476fd87b312d68b466c6e
---

# How Claude is accelerating protein design and analytical chemistry

The blog reports two Anthropic experiments. In the first, Mythos Preview and Opus 4.8 in Claude Science autonomously designed protein minibinders against 15 targets, succeeding on 14; in multi-target mode their hit rates were 26.7% and 22.6%, and Mythos Preview reached 35.1% in single-target mode, above the typical 10-15%. Wet-lab validation was independently performed by Adaptyv Bio and Twist Bioscience, yielding 354 confirmed binders. In the second, Claude Opus 5 analyzed raw NMR and LC-MS files from a contract lab with only a two-sentence prompt, completing analyses in 23 and 19 minutes; hydrogen counts differed from lab results by no more than 0.08 ¹H, and purity was 96.4% versus the lab's 96.33%.

## Practical use

Useful for understanding the actual performance of AI models in de novo protein binder design and routine chemical analysis (NMR/LC-MS data interpretation), including experimental setup, compute scale (up to 2,500 H100 hours per target), and publicly available prompts and datasets; the chemistry section also provides concrete steps readers can try themselves.

## Evidence and limitations

Results are self-reported by Anthropic; wet-lab validation came from third-party labs but broader characterization is still needed to confirm hit rates and affinity. None of 90 designs against MBP were confirmed to bind; protein minibinders are not a standard drug modality and high-affinity binders are only a first step in drug development; the reason Opus 4.8 succeeded on TNFα while Mythos Preview failed is unclear.

[Source](https://www.anthropic.com/research/Claude-accelerates-protein-design)
