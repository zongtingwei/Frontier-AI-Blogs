# GPT-Live System Card: Safety Evaluation of the Full-Duplex GPT-Live-1 Voice Models

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/8a1bac366bbe4e7ac08fbd86614186b2743ae5253517ca06c902f3497115805d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-07-08

The report introduces GPT-Live-1 and GPT-Live-1mini, full-duplex voice models that listen and respond continuously, adapt to pauses, interruptions, and speaking-rate changes, and decide immediately whether to speak or keep listening, with GPT-Live-1 planned as the default for paid users and mini for free users; they share flagship safety-training infrastructure and can delegate complex tasks to other models, including in evaluations, while system-level input and output checks can redirect or interrupt conversations, play spoken safety notices, provide text support resources, or end high-risk calls, using the text models' monitoring and enforcement infrastructure. Two new voice-native evaluations compare them with the predecessor powering Advanced Voice Mode: production prompts drawn from consented real audio after permission checks, PII removal, and de-identification, and synthetic adversarial audio targeting policy boundaries and rare edge cases; GPT-Live-1's production illicit-behavior score rises from 0.74 to 0.95 while emotional dependency falls from 0.88 to 0.82, and synthetic safety scores are generally comparable or better, but an August 4, 2026 update reruns all evaluations after discovering a mismatch between evaluation and final release configurations, presenting original and corrected scores side by side and identifying statistically significant regressions in some categories, including mini's illicit behavior from 0.94 to 0.91 and gore from 0.96 to 0.90, all still meeting safety release standards. Multiple rounds of red teaming cover childlike voices, impersonation, speaker identification, self-harm, emotional dependency, fraud, and audio-specific perturbations; the Safety Advisory Group concludes that neither model without delegation reaches High in the Preparedness Framework's biological and chemical, AI self-improvement, or cybersecurity categories, with cyber risk constrained by the absence of independent tool access and code execution.

## Practical use

The report explains full-duplex voice safety evaluation through real production audio and synthetic adversarial prompts, alongside system-level voice safety interventions. It also documents the disclosure and correction process for a pre-release evaluation configuration error, including an appendix comparing original and corrected results.

## Evidence and limitations

These company-reported voice-native evaluations deliberately emphasize difficult or adversarial cases without prevalence weighting, so scores do not represent safety across real usage traffic; production and synthetic benchmarks are complementary, and strong synthetic results may not transfer to production behavior. Red teaming excluded system-level mitigations, and Preparedness judgments reflect the evaluations available at the time, with no AI self-improvement evaluation run because the models were judged less capable than GPT-5.5 Thinking.

[Source](https://deploymentsafety.openai.com/gpt-live/gpt-live.pdf)
