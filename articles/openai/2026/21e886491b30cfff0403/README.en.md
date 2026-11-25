# More ways to move care forward with ChatGPT for Healthcare

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-16

The blog announces three updates to ChatGPT for Healthcare. A computer-use agent can perform multi-step workflows across existing medical software (e.g., processing referrals and moving documents between systems), with access controls and audit logs. Trusted clinical search improves finding, evaluating, and citing medical evidence, and in over 1,300 blinded physician reviews the updated version scored higher on all eight dimensions including factual correctness and safety. The Responses API adds medical model configurations including GPT-6.2 Astra and GPT-6.2 Sol; Astra ranked first on HealthBench Professional (525 physician-written tasks) with a length-adjusted score of 74.4%, averaging 23-second responses at $1.37 per API response. More than 20 healthcare plugins were also added, with examples covering appointment confirmation, insurance eligibility checks, and post-discharge follow-up.

## Practical use

Helps healthcare teams understand how to integrate EHR, hospital policy, and payer system information on one platform; developers can use the medical model configurations' benchmark scores, response speed, and cost data for selection; sample prompts show concrete multi-plugin combinations for care coordination and referral management.

## Evidence and limitations

Evaluation results come from OpenAI-reported benchmarks and blinded reviews; HealthBench Professional measures question answering and document drafting, which does not equate to improved clinical outcomes. Benchmarks were run at maximum reasoning settings, so real-world deployment results may differ; HIPAA-compliant workflows require a BAA and corresponding security settings, content is not used for model training, and plugin availability is as described in the blog at that time.

[Source](https://openai.com/index/more-ways-to-move-care-forward-with-chatgpt-for-healthcare)
