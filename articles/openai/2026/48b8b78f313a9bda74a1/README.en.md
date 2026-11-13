# GPT-6 Sol and GPT-6 Luna System Card: October 2026 Safety and Capability Update

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/1c34c6a00e161825b5a066c6e7616f55a8aedee5f04a4d819fa067b898a0c603.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-10-07

The report covers GPT-6 Sol and GPT-6 Luna, introduced by OpenAI in October 2026 across free and paid ChatGPT plans while Codex and ChatGPT Work still used September versions; the models were trained on diverse data and used reinforcement learning to develop extended internal reasoning before answering, with updated safety training for real-world use and cyber, biological, and violent misuse, while safety evaluations used the lowest deployed reasoning setting and capability evaluations used the highest reasoning intensity. Compared with their respective August GPT-5.6 versions, both generally improved on factuality, deception, and restriction-evasion metrics: instruction-hierarchy robustness reached 99.99% and 99.79%, and indirect prompt-injection scores reached 97.13% and 95.80%; length-adjusted HealthBench Professional scores were 55.2 and 48.2, versus 54.0 and 44.1 previously, and MentalHealthBench overall scores were 48.81 and 51.73, versus 47.53 and 45.11. The report classified both models as High capability in cybersecurity and biological and chemical domains, below the High threshold for AI self-improvement, and retained GPT-5.6 system-card safeguards; however, standard self-harm and some other evaluations regressed substantially, scores also declined for age-restricted content for teens, sexual content, and emotional reliance, and visual extremism safety rates fell to 0.868 and 0.834, with OpenAI reporting that human review found mostly low-severity issues and that it deployed additional classifiers and system-level mitigations.

## Practical use

The report provides category-specific baselines for model-version comparisons, red-team retesting, and risk reviews. Readers can distinguish safety findings at the lowest reasoning setting from capability findings at the highest, and include prompt injection, teen protection, and visual extremism in residual-risk checks.

## Evidence and limitations

All results come from OpenAI's own evaluations; older-model comparisons may use later versions, changes to graders and data limit comparisons across system cards, and difficult test sets generally omit full production safeguards, so their error rates cannot establish real-world incidence. Health and mental-health findings come from benchmark conversations rather than clinical validation, biological and cyber scores measure capabilities rather than wet-lab experiments or actual attacks, and exposure to publicly disclosed vulnerabilities, answer-length adjustments, and models recognizing evaluation environments can also affect interpretation.

[Source](https://deploymentsafety.openai.com/gpt-6-october/gpt-6-october.pdf)
