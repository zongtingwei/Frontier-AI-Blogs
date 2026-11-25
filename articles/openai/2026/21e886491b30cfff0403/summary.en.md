---
article_id: 21e886491b30cfff0403
source_content_hash: eca897a390ff532a2557d11f4d98ddaadff04094e0202b6ea70d6e97fa75610c
source_summary_hash: 8d52abf4211fa25298f9fba3f673a6ef21b2222524fffec2345bd8104e1fccb1
generated_at: '2026-11-25T00:48:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It earned a length-adjusted score of 74.4%, 6.3 percentage points ahead
  of the highest-scoring non-OpenAI system
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T00:48:29+00:00'
  input_hash: 2db61f7eb538f9c9b69a0f258a0da1da35d26e8c500aee92021cc853d767a58a
---

# More ways to move care forward with ChatGPT for Healthcare

The blog announces three updates to ChatGPT for Healthcare. A computer-use agent can perform multi-step workflows across existing medical software (e.g., processing referrals and moving documents between systems), with access controls and audit logs. Trusted clinical search improves finding, evaluating, and citing medical evidence, and in over 1,300 blinded physician reviews the updated version scored higher on all eight dimensions including factual correctness and safety. The Responses API adds medical model configurations including GPT-6.2 Astra and GPT-6.2 Sol; Astra ranked first on HealthBench Professional (525 physician-written tasks) with a length-adjusted score of 74.4%, averaging 23-second responses at $1.37 per API response. More than 20 healthcare plugins were also added, with examples covering appointment confirmation, insurance eligibility checks, and post-discharge follow-up.

## Practical use

Helps healthcare teams understand how to integrate EHR, hospital policy, and payer system information on one platform; developers can use the medical model configurations' benchmark scores, response speed, and cost data for selection; sample prompts show concrete multi-plugin combinations for care coordination and referral management.

## Evidence and limitations

Evaluation results come from OpenAI-reported benchmarks and blinded reviews; HealthBench Professional measures question answering and document drafting, which does not equate to improved clinical outcomes. Benchmarks were run at maximum reasoning settings, so real-world deployment results may differ; HIPAA-compliant workflows require a BAA and corresponding security settings, content is not used for model training, and plugin availability is as described in the blog at that time.

[Source](https://openai.com/index/more-ways-to-move-care-forward-with-chatgpt-for-healthcare)
