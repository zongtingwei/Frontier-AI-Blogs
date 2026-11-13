---
article_id: 2d454deae01c7a1e75af
source_content_hash: c8dfbe9817dd606c781957bbc3a6522896302d108b2787a42b5362f545afc2a6
source_summary_hash: 24c828781f49e6d69c6b03cce38ee93614956b70741b833e002a24e3278f5966
generated_at: '2026-11-13T15:27:18+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: a 0.38% absolute increase in refusal rates on production Claude.ai
  traffic
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: f54e26f36ece104755cd3036f0b375dafc62773dad53c3ce5b7e188741b4ae83
---

# Constitutional Classifiers: A Technical Report on Defending Against Universal Jailbreaks

Constitutional Classifiers use natural-language “constitutions” defining allowed and restricted content to generate synthetic training data for input and output classifiers that detect and block universal LLM jailbreaks, with token-by-token output classification enabling real-time interruption. A prototype fine-tuned from Claude 3.5 Sonnet underwent a HackerOne bug bounty with 405 invitees and an estimated mean of 4,720 red-teaming hours, with a 90% confidence interval of [3,242, 7,417]: no report elicited answers to all ten target CBRN questions at half the detail of a helpful-only model; under the stricter equal-detail criterion, a single report answered at most five questions and the strongest red teamer answered six across all submissions, although participants still extracted some harmful information and primarily exploited scoring-protocol weaknesses through benign rephrasing and long outputs that inflated scores. A subsequent version using Claude 3.5 Haiku classifiers and a chemical-weapons constitution rejected over 95% of held-out jailbreaks in automated evaluations versus 14% without classifiers, increased production-traffic refusals by 0.38 percentage points, and added 23.7% inference overhead; only 1.17% of streaming attacks leaked harmful content before interruption, and the report also presents robustness improvements with greater model size, data volume, and augmentation, alongside a simplified uplift model.

## Practical use

The report explains the full training and threshold-setting workflow for constitution-driven synthetic data, automated red-team data augmentation, and streaming output classifiers. Appendices provide example constitutions, scoring rubrics, implementation details—including harmlessness constitutions, base-model initialization, and refusal-sample filtering—and methods for estimating red-teaming hours, supporting the design of LLM safety classifiers and jailbreak benchmarks.

## Evidence and limitations

The prototype's emphasis on robustness caused it to reject approximately 44% of Claude.ai traffic and produced a 26.05% false-positive rate on GPQA chemistry questions; the human red-team sample was limited, incentives covered only the half-detail threshold, new attacks remain possible, and the automated-evaluation system had not undergone targeted human red teaming. Estimated uplift reductions rely on simplifying assumptions such as independent steps and are illustrative, while evaluations cover only chat scenarios with predefined queries and rubrics struggle to distinguish general knowledge from actionable information.

[Source](https://arxiv.org/pdf/2501.18837)
