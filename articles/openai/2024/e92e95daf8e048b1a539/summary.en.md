---
article_id: e92e95daf8e048b1a539
source_content_hash: d990ad74c8775f797d82753571b5e657ea5cc63a6ec38019f4ae7968b7c82f8d
source_summary_hash: 3128cca0bf7ff248376230228644d927df2eefeb55484337ec8b86c02296648a
generated_at: '2026-11-13T10:50:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Only questions where both AI trainers’ answers agreed were included.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 7589913e72af655aebba182b9c6fd6b95274ad1679192f0f101139307706c2ae
---

# Introducing SimpleQA

SimpleQA is an open-source factuality benchmark with 4,326 short questions requiring single, verifiable answers, included only after two independent annotators agreed. Evaluations classify answers as correct, incorrect, or not attempted, and compare models' offline factual performance and confidence calibration. The authors report that tested models generally overestimate their own confidence, and estimate via sampled review that the dataset itself has roughly a 3% error rate.

## Practical use

Suited for evaluating accuracy, incorrect answers, and abstention in short factual QA, and for studying whether self-reported confidence or answer consistency tracks real accuracy.

## Evidence and limitations

Most questions were selected to elicit hallucinations from specific models, and the dataset still contains ambiguous or conflicting sources; the article explicitly states it is unresolved whether short-answer performance generalizes to long-form content containing many facts.

[Source](https://openai.com/index/introducing-simpleqa)
