---
article_id: 1b2bfa31a560671d4b8e
source_content_hash: 4c9c450ba1c1dacc043d57963beb16c76b059169aff873606143c45350bb894a
source_summary_hash: 7e8aba943178a6ee45dbc6d5201cf35e987286ccc7a6e34544b7bacc515bc0eb
generated_at: '2026-11-13T15:33:03+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Our results show no indicators of catastrophic risk, and therefore
  we classify all of our Claude 3 models as ASL-2
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: b191219534e3dee6c295611b41192b66403c309cfb58dad02525a60cb06cb326
---

# The Claude 3 Model Family Technical Report: Opus, Sonnet, and Haiku

The report introduces Claude 3 Opus, Sonnet, and Haiku, multimodal models accepting images and producing text, trained through pretraining, RLHF, and Constitutional AI, with an August 2023 knowledge cutoff; reported scores include Opus at 86.8% on 5-shot MMLU, 90.7% on 0-shot multilingual MGSM, approximately 50.4% on 0-shot chain-of-thought GPQA Diamond versus 60–80% for domain experts, and 84.9% on HumanEval, plus Sonnet at 89.2% on AI2D scientific diagrams. Production models offered 200K-token context windows, internal tests supported at least 1M tokens, and Opus averaged 99.4% recall across tested lengths on Needle In A Haystack. Opus reduced erroneous refusals on XSTest to 9% from Claude 2.1's 35.1%, and the report classified all Claude 3 models as ASL-2 after Responsible Scaling Policy evaluations of biological, cyber, and autonomous replication and adaptation risks found no indicators of catastrophic risk.

## Practical use

The report documents the specifications, training methods, multilingual and long-context capabilities, and benchmark comparisons with GPT-4 and Gemini models for the Claude 3 family released in March 2024. Its ASL-2 catastrophic-risk evaluation designs and results support historical model comparisons and research into frontier-model safety evaluation methods at that time.

## Evidence and limitations

All evaluation results are reported by Anthropic, human preference evaluations rely on crowdsourced scenarios acknowledged to be noisy and imperfectly representative of actual use, and some comparison scores, including GPT-4's MATH and MGSM results, come from third-party reports with differing evaluation settings. Catastrophic-risk testing does not rule out all risks, capabilities may have been insufficiently elicited, and methods were still evolving; the models can hallucinate image content, perform less well in low-resource languages, and refuse to identify people in images.

[Source](https://www-cdn.anthropic.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627/Model_Card_Claude_3.pdf)
