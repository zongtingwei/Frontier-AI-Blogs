---
article_id: 71ce06f7754d39f2f653
source_content_hash: a54f0aeb9832e479c10b0e76718c18607c40f301e99d31e15ba4d567c420f659
source_summary_hash: 19054b4d76d21e2e1aa76dd91dd76bc91831063fb418137ebfdbe433d92ca0b0
generated_at: '2026-12-30T03:28:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Evaluating and Improving Natural Language Autoencoders
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-30T03:29:06+00:00'
  input_hash: 9a895579850a53d028265320dc6b128dab6e87162d03bad456b587b8a6cf1742
---

# Evaluating and Improving Natural Language Autoencoders

This report proposes audit-based evaluations for natural language autoencoders (NLAs, composed of an activation verbalizer and activation reconstructor jointly trained to minimize MSE): testing whether NLAs can reveal latent knowledge the model cannot verbally report (blog author age, PG-19 historical period, ICNALE native language), whether MMLU multiple-choice errors are caused by misleading hints, and whether the model silently fabricates when tools are broken. A baseline NLA is initialized from Qwen3-8B, reads its layer-24 activations, and is trained with GRPO on FineWeb for 500 steps (batch 256, 3 seeds), with Claude Opus 4.8 as LLM judge. Four improvements are introduced—multi-layer input (28 stacked slots from layers 8–35), attention pooling over early-position activations, 50 steps of end-stage factuality supervision (rewarding verifiable-true statements, penalizing false ones), and multi-scale training with mean pooling over w in {4, 16, 64, 256}—combined into an improved NLA that beats the baseline by up to about 20 percentage points on most evaluations; applying supervision for the whole run instead makes verbalization vaguer. In training dynamics, all evaluations improve substantially in the first 100 steps, but MATH and historical-period evaluations degrade with further training, while hint-influence and blog-age evaluations barely respond to any intervention.

## Practical use

Useful for understanding how to design audit evaluations with ground truth for activation-interpretability methods like NLAs (latent knowledge, hint influence, fabrication detection), and for borrowing concrete training changes such as multi-layer input, attention pooling, end-stage factuality supervision, and multi-scale training. The report also gives conditions for transferring evaluations to other models and open-sources the training and evaluation pipeline code.

## Evidence and limitations

Main conclusions are based on Qwen3-8B and its layer-24 activations; latent-knowledge evaluations do not apply to stronger models like Claude Opus 4.8, which can infer attributes directly from text. The hint-influence evaluation targets counterfactual behavior, and prior work found NLAs show no improvement over a baseline that reads only transcribed text, possibly because activations lack the relevant information; fabrication evaluation has high seed noise and is not used to compare NLA variants; LLM judges (Opus/Sonnet) themselves are a dependency of the judgments; and the cited Claude Opus 4.8 audit cases come from Anthropic's system card at the time, a historical product description.

[Source](https://arxiv.org/pdf/2611.19507)
