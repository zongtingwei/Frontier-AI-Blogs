# GPT-4 Technical Report

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/c33a66dadca2388d7b172d6293b00dc32b71110c6f38fafe0d41112e61be7774.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-03-14

GPT-4 is a large Transformer-based multimodal model that accepts images and text, generates text, and undergoes RLHF alignment after pretraining; the report emphasizes predictable scaling, with power laws fitted to smaller models trained using no more than 1/1,000 to 1/10,000 of GPT-4’s compute accurately predicting final loss and HumanEval-subset pass rates. Reported performance includes roughly the top 10% on a simulated Uniform Bar Exam versus GPT-3.5’s bottom 10%, MMLU 86.4% and performance above the English-language state of the art in 24 of 26 languages, HumanEval 67.0%, and GSM-8K 92.0% with some training-set inclusion; safety results include an 82% reduction in responses to disallowed-content requests versus GPT-3.5, a 29% improvement in compliance with sensitive requests, and 0.73% toxic output on RealToxicityPrompts. The report details expert red teaming, a rule-based reward model (RBRM) safety pipeline, contamination checks suggesting little effect on most exams, and System Card risk assessments, while acknowledging hallucinations, poorer calibration after RLHF, a knowledge cutoff around September 2021, and nondisclosure of architecture, model size, and training details for competitive and safety reasons.

## Practical use

The report gives concrete methods and numerical results for GPT-4’s historical capability evaluations, including simulated exams, contamination checks, and benchmark comparisons, as well as extrapolation of loss and capabilities through predictable scaling. Its RBRM pipeline, expert red teaming, and System Card risk analysis can inform large-model evaluation and safety-report design.

## Evidence and limitations

Results are self-reported by OpenAI without architecture, parameter count, training-data, or compute details, and inclusion of part of the GSM-8K training set in pretraining places that score between genuine few-shot transfer and benchmark-specific tuning. Evaluations concern a particular model snapshot, some exams had contamination—including 100% for GRE Writing and AP English essays—calibration declined substantially after RLHF, and jailbreak mitigations could still be bypassed.

[Source](https://arxiv.org/pdf/2303.08774)
