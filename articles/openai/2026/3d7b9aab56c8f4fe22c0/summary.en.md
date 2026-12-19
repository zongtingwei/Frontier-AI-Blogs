---
article_id: 3d7b9aab56c8f4fe22c0
source_content_hash: 6911832652c9f8aaf448fea30b7687e6e9c52f77037b7a19a5d94892ff71448a
source_summary_hash: f35765133c8779e5a2ba4017ca3127310cda08c28734c8623de038f8daaeb9ad
generated_at: '2026-12-19T06:34:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a new open benchmark for measuring how AI systems respond in realistic
  mental health conversations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:15+00:00'
  input_hash: 05d09020665f6ee89cb1068805d24b415a857926a88ef0692748400c8a0b4a4c
---

# Introducing MentalHealthBench

OpenAI built MentalHealthBench, an open benchmark for evaluating AI responses in realistic mental health conversations, developed with over 80 licensed psychologists and psychiatrists from 22 countries across 19 languages. It uses privacy-preserving synthetic conversations covering four user types (adults, adolescents aged 13-17, caregivers, and clinicians) across multiple languages and regions, categorized by acuity into non-acute, high-acute, and emergency. Each conversation is reviewed by at least three experts to produce a weighted scoring rubric from -10 to +10, which the automated grader GPT-5.6 Sol uses to evaluate model responses, with total scores decomposable into ten behavioral dimensions such as safety and appropriately obtaining context.

## Practical use

Gives researchers a reusable open evaluation tool and methodology: they can run assessments themselves, pinpoint model weaknesses across specific behavioral dimensions of mental health conversations, and reference the expert-consensus scoring rubric design to build similar benchmarks.

## Evidence and limitations

The benchmark uses synthetic conversations whose scenario mix does not reflect ChatGPT's real usage frequency, and the system-message-based age declaration for adolescent users may not cover all product safeguards. Automated grading depends on GPT-5.6 Sol, results are officially self-reported, and they cannot be equated with real clinical outcomes—ChatGPT explicitly does not replace professional treatment.

[Source](https://openai.com/index/introducing-mentalhealthbench)
