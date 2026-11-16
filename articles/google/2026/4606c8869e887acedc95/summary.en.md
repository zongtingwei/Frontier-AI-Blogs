---
article_id: 4606c8869e887acedc95
source_content_hash: ace19b1dd60b5dbb378734e715b350d477b80ff5c75079b5a4c758db203521a8
source_summary_hash: 599c7a932f2087d0a0d77b8c5f7e068293c235c8c8438b7a73eb298d054b1d71
generated_at: '2026-11-16T11:07:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: expert physicians performed better than the AI system overall
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:01+00:00'
  input_hash: bdb9e2a8521d0af22d3cff2bf4f885634778eec845deaffb88461afb0d809204
---

# AI Co-Clinician: A Research Initiative for Collaborative Healthcare AI

Google DeepMind announces the AI co-clinician research initiative, envisioning "triadic care" where AI assists patients under a physician's clinical authority. In blinded head-to-head evaluation of 98 realistic primary care queries, the system recorded zero critical errors in 97 cases, outperforming two widely used physician AI tools; it surpassed other frontier models on open-ended (non-MCQ) RxQA OpenFDA medication questions. A real-time multimodal simulated telemedicine study built on Gemini and Project Astra (20 synthetic scenarios, 10 physician patient-actors) found the AI matched or exceeded primary care physicians in 68 of 140 assessed consultation areas, while expert physicians performed better overall, especially on red flags and critical physical examinations.

## Practical use

Details evaluation methods and results for clinician-facing evidence synthesis, medication QA, and patient-facing real-time multimodal interaction, plus the dual-agent safety architecture (Planner monitoring Talker).

## Evidence and limitations

All evaluations are simulations with synthetic scenarios and have not been used for real diagnosis or treatment; the blog explicitly states the research collaborations are not intended for diagnosis, treatment, or medical advice at this stage; the telemedicine comparison was an interface-blinded crossover simulation study.

[Source](https://deepmind.google/blog/ai-co-clinician)
