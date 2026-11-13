# The Claude 3 Model Family Technical Report: Opus, Sonnet, and Haiku

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/a96214e5d495dec76f6120891233aa97a73386b35b065a6709840b07588ed118.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces Claude 3 Opus, Sonnet, and Haiku, multimodal models accepting images and producing text, trained through pretraining, RLHF, and Constitutional AI, with an August 2023 knowledge cutoff; reported scores include Opus at 86.8% on 5-shot MMLU, 90.7% on 0-shot multilingual MGSM, approximately 50.4% on 0-shot chain-of-thought GPQA Diamond versus 60–80% for domain experts, and 84.9% on HumanEval, plus Sonnet at 89.2% on AI2D scientific diagrams. Production models offered 200K-token context windows, internal tests supported at least 1M tokens, and Opus averaged 99.4% recall across tested lengths on Needle In A Haystack. Opus reduced erroneous refusals on XSTest to 9% from Claude 2.1's 35.1%, and the report classified all Claude 3 models as ASL-2 after Responsible Scaling Policy evaluations of biological, cyber, and autonomous replication and adaptation risks found no indicators of catastrophic risk.

## Practical use

The report documents the specifications, training methods, multilingual and long-context capabilities, and benchmark comparisons with GPT-4 and Gemini models for the Claude 3 family released in March 2024. Its ASL-2 catastrophic-risk evaluation designs and results support historical model comparisons and research into frontier-model safety evaluation methods at that time.

## Evidence and limitations

All evaluation results are reported by Anthropic, human preference evaluations rely on crowdsourced scenarios acknowledged to be noisy and imperfectly representative of actual use, and some comparison scores, including GPT-4's MATH and MGSM results, come from third-party reports with differing evaluation settings. Catastrophic-risk testing does not rule out all risks, capabilities may have been insufficiently elicited, and methods were still evolving; the models can hallucinate image content, perform less well in low-resource languages, and refuse to identify people in images.

[Source](https://www-cdn.anthropic.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627/Model_Card_Claude_3.pdf)
