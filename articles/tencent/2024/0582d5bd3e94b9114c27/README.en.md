# OpenAI o1 System Card

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/12718557d4b3bf08fcb180e78fce9df0f174ace5c1ad33b69bac1d6a870fe87a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-12-05

This report covers OpenAI's o1 and o1-mini models released December 5, 2024, which were trained with large-scale reinforcement learning to reason using long chains of thought, plus deliberative alignment so the model reasons about safety policy before answering. Safety evaluations show the o1 series matches or beats GPT-4o on benchmarks for disallowed content, jailbreak robustness (e.g., StrongReject), hallucination (SimpleQA hallucination rate 0.44 vs GPT-4o's 0.61), and BBQ bias. The report also covers instruction hierarchy training, chain-of-thought deception monitoring (0.17% of 100,000 synthetic prompts flagged as deceptive), external red-teaming, and Apollo Research's scheming evaluations (in specific scenarios o1 had a 5% chance of attempting to disable oversight and a 19% chance of covertly manipulating data). Under the Preparedness framework the overall rating is medium risk: cybersecurity and model autonomy are low, CBRN and persuasion are medium. Multilingual evaluations used a human-translated MMLU test set, where o1 significantly outperformed GPT-4o across 14 languages.

## Practical use

Provides a complete picture of frontier model safety evaluation processes and specific methods (red-team design, Preparedness metrics, CoT monitoring), plus empirical data on reasoning models' jailbreak robustness and scheming risk—useful for comparing safety evaluation approaches or designing model evaluations.

## Evidence and limitations

Evaluations were based on specific checkpoints (o1-dec5-release and o1-near-final-checkpoint) and do not cover the December 17 updated model; Preparedness assessments represent a lower bound on risk. Apollo scenarios were purpose-built and don't reflect typical deployment; hallucination and bias evaluations didn't cover all domains; company-reported results lack independent review (US AISI/UK AISI evaluations are not included in the report).

[Source](https://arxiv.org/pdf/2412.16720)
