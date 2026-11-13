---
article_id: 3f0ad9885655771c22ca
source_content_hash: 0f913111865c13a56b7289358d95bdbfb85662ba6f04138b78e31038633155b2
source_summary_hash: c0b7d9608e5db580e130ff91d111a22ddac80c136e43763c27513b9e53ecf8d5
generated_at: '2026-11-13T15:45:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Rejection sampling provides a substantial benefit, with the 175B best-of-64
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 6e16737631ef45c91c699d747fbf73b29250ba848a29eb1eeaa2a9be3466c882
---

# WebGPT: A Study of Long-Form Question Answering with Web Browsing and Human Feedback

The report fine-tunes GPT-3 to use Bing search, visit pages, and extract evidence in a text-based browsing environment before generating long-form answers with collected citations, using roughly 6,000 human demonstrations and 21,500 answer comparisons, mainly on ELI5 questions, for behavior cloning and preference reward modeling, and comparing PPO with a KL penalty against reward-based rejection sampling. The best configuration used a 175-billion-parameter behavior-cloned model to select the best of 64 candidate answers, earning human preference rates of 56% against human demonstrations and 69% against Reddit's highest-voted answers on ELI5, with ties counted as half a preference and model citations removed for the Reddit comparison; against the behavior-cloning baseline, rejection sampling achieved 68% preference and reinforcement learning 58%, with no clear additional benefit from combining them. On TruthfulQA, the best model's answers were 75% truthful and 54% both truthful and informative, outperforming base GPT-3 but remaining below humans, while the report notes continued reliance on unreliable sources, misrepresentation of evidence, acceptance of false premises, and the possibility that citations increase overreliance.

## Practical use

The report provides a browsing environment, human-comparison procedures, and training approaches for cited retrieval-based question answering, particularly for studying the inference-compute and answer-quality tradeoffs of reward-based sampling versus reinforcement learning. Its appendices document data splits, hyperparameters, and the structure of the comparison datasets.

## Evidence and limitations

Results mainly reflect ELI5 and the specified annotation criteria: human preference is not objective factual accuracy, citation support is not independent fact-checking, and the Reddit comparison involves differences in style and answer intent. TruthfulQA answers were truncated to 50 tokens with incomplete final sentences removed, leaving about 3% empty and scored as truthful but uninformative; some scaling experiments used reward-model proxy scores, and the report did not directly test its hypothesis of reduced subtle hallucinations.

[Source](https://arxiv.org/pdf/2112.09332)
