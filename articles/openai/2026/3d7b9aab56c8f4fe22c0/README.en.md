# Introducing MentalHealthBench

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-23

OpenAI built MentalHealthBench, an open benchmark for evaluating AI responses in realistic mental health conversations, developed with over 80 licensed psychologists and psychiatrists from 22 countries across 19 languages. It uses privacy-preserving synthetic conversations covering four user types (adults, adolescents aged 13-17, caregivers, and clinicians) across multiple languages and regions, categorized by acuity into non-acute, high-acute, and emergency. Each conversation is reviewed by at least three experts to produce a weighted scoring rubric from -10 to +10, which the automated grader GPT-5.6 Sol uses to evaluate model responses, with total scores decomposable into ten behavioral dimensions such as safety and appropriately obtaining context.

## Practical use

Gives researchers a reusable open evaluation tool and methodology: they can run assessments themselves, pinpoint model weaknesses across specific behavioral dimensions of mental health conversations, and reference the expert-consensus scoring rubric design to build similar benchmarks.

## Evidence and limitations

The benchmark uses synthetic conversations whose scenario mix does not reflect ChatGPT's real usage frequency, and the system-message-based age declaration for adolescent users may not cover all product safeguards. Automated grading depends on GPT-5.6 Sol, results are officially self-reported, and they cannot be equated with real clinical outcomes—ChatGPT explicitly does not replace professional treatment.

[Source](https://openai.com/index/introducing-mentalhealthbench)
