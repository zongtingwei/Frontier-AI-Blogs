---
article_id: 6e8121f89f06759279f7
source_content_hash: 54726e666d22f7d499b39c671959589a97c8d2ec44fb045ae91f04849017889a
source_summary_hash: cdd8fe6b9aab6b528d43ba35778df950828327b215e8b49a89717e62a2ca8544
generated_at: '2026-11-13T15:28:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Claude 2 was developed by Anthropic and released in July 2023.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 996aea8ec36efa48d3c8b7d11de2d32db7b210ebc05ab18abe68e6d50865e6ea
---

# Anthropic Claude Model Card and Evaluations: Claude 2 and the Claude 2.1 Appendix

Anthropic’s model card focuses on Claude 2, released in July 2023, and adds a Claude 2.1 appendix dated November 21, 2023; it describes a transformer trained through unsupervised learning, RLHF, and Constitutional AI with supervised and reinforcement learning stages, using data through early 2023, about 10% of it non-English. Alignment evaluations include task-specific human-preference Elo ratings, where Claude 2 exceeded Claude 1.3 in helpfulness and honesty with similar harmlessness, lower BBQ bias than Claude 1, TruthfulQA, a 438-question HHH evaluation, and 328 held-out harmfulness prompts, of which only four responses were judged more harmful than a fixed refusal and three of those were found harmless on human inspection; capability results include Flores 200 translation across 43 languages, training for 200K-token contexts with 100K supported at release and per-token loss following a power-law-plus-constant trend with position, Codex 71.2%, GSM8k 88.0%, MMLU 78.5%, ARC-Challenge 91.0%, GRE Verbal 165 at roughly the 95th percentile, MBE 76.5%, and USMLE Steps 1–3 scores of 68.9%, 63.3%, and 67.2%. The appendix reports that Claude 2.1 expanded supported context to 200K tokens and, in internal long-document faithfulness evaluations, reduced incorrect answers by 30% and false judgments that a document supported a claim by a factor of 3–4; the report acknowledges continuing fabrication, bias, and jailbreak vulnerabilities.

## Practical use

The card provides primary-source information on Claude 2’s training, alignment and capability evaluations, benchmark scores, and official statements about safety risks, the training-data cutoff, and usage limits, including no internet access and unsuitability as the sole resource in high-risk settings. It supports historical comparisons with later models and reviews of model evaluation methods.

## Evidence and limitations

Training data and evaluation details are self-reported by Anthropic, model size is undisclosed, and standardized-test results cover multiple-choice sections, with USMLE Step 3 non-multiple-choice questions untested and image questions removed or transcribed. Long-document faithfulness evaluation was described as preliminary, harmfulness assessment relied on an automated preference model plus human spot checks across only 328 prompts, and the findings describe the 2023 releases rather than current models.

[Source](https://assets.claude.com/5c49cc247484cecf107c699baf29250302e5da70.pdf)
