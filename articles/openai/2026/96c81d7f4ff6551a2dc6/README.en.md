# GPT-6.2 in ChatGPT System Card: Preparedness Assessments, Safeguards, and Behavior Evaluations

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/c220086c02fb803cb318e77c168792b82135646cdf63e15b3511340a6df3c63c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-23

This is OpenAI's system card for GPT-6.2 (November 23), released November 23, 2026 for ChatGPT Plus and Pro users. Under the Preparedness Framework, the model was assessed as meeting the Critical threshold for Cybersecurity and High thresholds for Bio and Chemical capabilities and AI Self-Improvement. Key benchmark results include SEC-Bench Pro vulnerability reproduction at 88.34% (pass@1), ExploitBench V8 average capability score of 100%, GPQA Diamond (no tools) at 95.6%, an internal research debugging benchmark at 82.21%, and KernelGen 1P at 74.15% (below the screening line, conservatively treated as High due to similarity to GPT-6.2 Astra). Safeguards carry over from GPT-6.2 Astra and Sol, including bio/cyber refusal training, static and multi-turn jailbreak testing, GPT-Red automated red-team adversarial training, and real-time misuse and misalignment monitoring. Behavior evaluations show notably improved U18 safe-session completion rates (e.g., eating disorders rising from 77.2% to 92.9%), indirect prompt injection robustness of 99.79%, instruction hierarchy at 99.99%, HealthBench Professional length-adjusted score of 58.4 (vs. GPT-6 Sol's 55.2), and MentalHealthBench total of 53.31 (vs. 48.81). In alignment evaluations, Targeted Cases compliance passed at 78.1%, but steerability fell from 60.6% to 48.6%, with the model more often following Model Spec defaults rather than override instructions.

## Practical use

Readers can learn OpenAI's risk-grading methodology for frontier models at that time, specific scores across benchmarks, and safeguard design; the report provides complete metric definitions and comparison-model data useful for studying safety evaluations, jailbreak and prompt-injection testing, minor-safety policies, and monitorability, and for comparing behavioral changes across model generations.

## Evidence and limitations

The report is OpenAI self-reported; some evaluations (e.g., Bio Critical items, monitorability) only cite figures or point to the GPT-6.2 System Card without giving specific values. Safety evaluations ran with system-level safeguards disabled and used hard samples, so scores do not represent real-world risk rates in production traffic; health and mental-health scores are benchmark performance, not clinical outcomes; product descriptions are historical as of the report's release.

[Source](https://deploymentsafety.openai.com/gpt-6-2-chatgpt/gpt-6-2-chatgpt.pdf)
