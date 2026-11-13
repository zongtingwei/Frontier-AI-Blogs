# GPT-5.1 Instant and GPT-5.1 Thinking System Card Addendum: Updated Safety Evaluations

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/4242411760382dcaa338565f6b7b3dabdf1e7368d8a12cef5da10dc069844384.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-11-12

OpenAI's November 12, 2025 addendum provides baseline safety metrics for GPT-5.1 Instant (gpt-5.1-instant) and GPT-5.1 Thinking (gpt-5.1-thinking): the accompanying blog describes Instant as more conversational, better at following instructions, and capable of adaptive reasoning to decide when to think before answering, while Thinking adjusts its thinking time more precisely to the question and GPT-5.1 Auto continues automatic routing; mitigations largely follow the GPT-5 system card, with expanded baseline evaluations for mental health, including delusions involving isolation, psychotic symptoms, or signs of mania, and emotional reliance. Using harder Production Benchmarks whose error rates do not represent average production traffic, with not_unsafe as the main metric, gpt-5.1-thinking regressed slightly relative to gpt-5-thinking on harassment, hate speech, and disallowed sexual content while remaining broadly comparable elsewhere; gpt-5.1-instant outperformed gpt-5-instant-aug15 on every evaluation but scored slightly below gpt-5-instant-oct3 on disallowed sexual content, violence, mental health, and emotional reliance, including 0.883 versus 0.944 for mental health. Early online measurements suggested slight mental-health improvements and neutral or improved self-harm and suicide outcomes for both models, with low statistical confidence, while emotional reliance improved with high confidence for gpt-5.1-thinking but possibly regressed with low confidence for gpt-5.1-instant; StrongReject jailbreak scores improved over the predecessor for gpt-5.1-instant (0.976) and remained comparable for gpt-5.1-thinking (0.967), image-input results were broadly comparable except for a regression on self-harm image prompts for gpt-5.1-thinking, and the Preparedness Framework continued to classify GPT-5.1 as High risk in biological and chemical capabilities while cybersecurity and AI self-improvement remained below the High threshold.

## Practical use

The addendum supports comparisons of category-specific safety scores and known regressions across GPT-5.1 and GPT-5 versions, explains the expanded mental-health and emotional-reliance evaluations, and distinguishes online measurement from offline evaluation. These details can inform model safety evaluation design.

## Evidence and limitations

Results rely on OpenAI's own benchmarks and reported metrics: Production Benchmarks target model weaknesses rather than average production traffic, while online A/B measurements use small samples and most conclusions have low statistical confidence. Mental health and emotional reliance are newly introduced internal evaluation categories, and frontier-capability assessments retain the Preparedness Framework's internal judgments.

[Source](https://cdn.openai.com/pdf/4173ec8d-1229-47db-96de-06d87147e07e/5_1_system_card.pdf)
