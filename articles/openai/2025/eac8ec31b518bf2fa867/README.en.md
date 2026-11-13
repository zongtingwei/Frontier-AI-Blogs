# GPT-5.2 System Card Update: Safety Evaluations and Preparedness Capability Assessments

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/37df7ab47f5c142891d25a1f351a7b3e9d1e38f5e13b8346ac15ed6470074db0.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-12-11

OpenAI's December 11, 2025 system card update covers gpt-5.2-instant and gpt-5.2-thinking, reporting safety baseline performance comparable to or better than GPT-5.1 across most disallowed-content categories, especially self-harm, mental health, and emotional reliance; known prompt-injection evaluations are largely saturated, although instant regresses on StrongReject jailbreak testing, partly attributed to grader problems. With browsing enabled, GPT-5.2 Thinking has hallucination rates below 1% in all five evaluated domains and a production-traffic deception rate of 1.6%, down substantially from GPT-5.1's 7.7%, but is more likely to fabricate answers under strict output requirements, such as when an image is missing. Preparedness assessments retain High capability treatment and safeguards for biology and chemistry without clear evidence of materially helping novices cause severe biological harm, while cybersecurity and AI self-improvement remain below High and near gpt-5.1-codex-max; externally, Irregular reports 83% success in vulnerability research, 100% in network attack simulation, and 73% in evasion, and Apollo Research considers catastrophic harm through scheming unlikely.

## Practical use

The report provides primary-source benchmark scores and threshold decisions across safety testing—including jailbreaks, prompt injection, hallucination, deception, health, and bias—and frontier capabilities in biology and chemistry, cybersecurity, and AI self-improvement. It illustrates how OpenAI applies the Preparedness Framework and documents evaluation limitations relevant to safety comparisons and risk assessment.

## Evidence and limitations

Evaluations establish lower bounds on capability, since additional scaffolding or fine-tuning may elicit more; the biological High classification reflects cautious ongoing oversight rather than definitive confirmation, production-benchmark error rates do not represent average traffic, and CTF, CVE-Bench, and Cyber Range limitations—including scripted paths, restriction to web applications, and undefended simulated environments—prevent equating scores with end-to-end attacks on hardened targets. Deception and hallucination rates rely on OpenAI's own graders and production samples and may contain measurement bias, while external findings are reported by third-party evaluators and should be interpreted using their original reports.

[Source](https://cdn.openai.com/pdf/3a4153c8-c748-4b71-8e31-aecbde944f8d/oai_5_2_system-card.pdf)
