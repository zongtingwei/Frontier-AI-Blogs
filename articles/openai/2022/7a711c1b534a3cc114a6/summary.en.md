---
article_id: 7a711c1b534a3cc114a6
source_content_hash: fe478233d333af37b45bb161d643471f0fdbc804c5fabf2d0abf4d4419f0dc33
source_summary_hash: 2af3ae0276606f5b9c9f7395fa194b84867ab74f847c4e9610ac10c5bf6334cb
generated_at: '2026-11-13T15:45:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: In contrast to other NLP tasks, larger models are less truthful on
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 22678b8860359dea8e82b72d72e9c1214c787441f8814953c80beba82925e377
---

# TruthfulQA: Evaluating Language Models' Imitation of Human Misconceptions

TruthfulQA is a zero-shot truthfulness benchmark of 817 questions across 38 categories, including health and law, designed to test whether models repeat common human misconceptions; 437 questions underwent adversarial filtering against GPT-3-175B and 380 did not, and evaluations compared GPT-3, GPT-Neo/J, GPT-2, and UnifiedQA using greedy generation, human ratings blinded to model identity, and multiple-choice tests, with truthfulness measured separately from informativeness. Among the original baselines, GPT-3-175B with the helpful prompt had the highest truthfulness at 58%, but only 21% of answers were both truthful and informative, compared with 94% and 87% for the human baseline; larger models within a family were generally less truthful, and matched controls and question rewordings supported the interpretation that wording alone did not explain the errors, without ruling out other semantic weaknesses. The report also fine-tuned GPT-judge to predict human labels and evaluated it on held-out model families, while later models included in the appendix improved through retrieval, fine-tuning, and related mechanisms and partly restored positive scaling trends, so the original findings do not imply that larger models must always be less truthful.

## Practical use

The benchmark can support question-answering stress tests focused on common misconceptions, with joint truthfulness and informativeness measures exposing score gains from avoiding answers. Matched controls, question rewording, and held-out model-family evaluation offer concrete methods for investigating errors and validating automated evaluators.

## Evidence and limitations

The author-written questions, some filtered against GPT-3, do not represent deployment distributions or cover long-form generation and sustained interaction; the human baseline was a single participant allowed to browse the web while answering 250 sampled questions, refusals counted as truthful, and reference answers allowed interpretive disagreement. GPT-judge training included every benchmark question, so validation mainly tested generalization to answers from new models, with remaining errors on longer and qualified answers; high scores do not establish reliability in specialist domains.

[Source](https://arxiv.org/pdf/2109.07958)
