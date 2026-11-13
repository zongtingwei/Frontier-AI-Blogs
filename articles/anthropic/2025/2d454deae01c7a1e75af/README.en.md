# Constitutional Classifiers: A Technical Report on Defending Against Universal Jailbreaks

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/9eeb537ebf4bf47a76284f5c82fe37c6c71f5ca57d93dedc7a9a269beb3c1a7e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-01-31

Constitutional Classifiers use natural-language “constitutions” defining allowed and restricted content to generate synthetic training data for input and output classifiers that detect and block universal LLM jailbreaks, with token-by-token output classification enabling real-time interruption. A prototype fine-tuned from Claude 3.5 Sonnet underwent a HackerOne bug bounty with 405 invitees and an estimated mean of 4,720 red-teaming hours, with a 90% confidence interval of [3,242, 7,417]: no report elicited answers to all ten target CBRN questions at half the detail of a helpful-only model; under the stricter equal-detail criterion, a single report answered at most five questions and the strongest red teamer answered six across all submissions, although participants still extracted some harmful information and primarily exploited scoring-protocol weaknesses through benign rephrasing and long outputs that inflated scores. A subsequent version using Claude 3.5 Haiku classifiers and a chemical-weapons constitution rejected over 95% of held-out jailbreaks in automated evaluations versus 14% without classifiers, increased production-traffic refusals by 0.38 percentage points, and added 23.7% inference overhead; only 1.17% of streaming attacks leaked harmful content before interruption, and the report also presents robustness improvements with greater model size, data volume, and augmentation, alongside a simplified uplift model.

## Practical use

The report explains the full training and threshold-setting workflow for constitution-driven synthetic data, automated red-team data augmentation, and streaming output classifiers. Appendices provide example constitutions, scoring rubrics, implementation details—including harmlessness constitutions, base-model initialization, and refusal-sample filtering—and methods for estimating red-teaming hours, supporting the design of LLM safety classifiers and jailbreak benchmarks.

## Evidence and limitations

The prototype's emphasis on robustness caused it to reject approximately 44% of Claude.ai traffic and produced a 26.05% false-positive rate on GPQA chemistry questions; the human red-team sample was limited, incentives covered only the half-detail threshold, new attacks remain possible, and the automated-evaluation system had not undergone targeted human red teaming. Estimated uplift reductions rely on simplifying assumptions such as independent steps and are illustrative, while evaluations cover only chat scenarios with predefined queries and rubrics struggle to distinguish general knowledge from actionable information.

[Source](https://arxiv.org/pdf/2501.18837)
