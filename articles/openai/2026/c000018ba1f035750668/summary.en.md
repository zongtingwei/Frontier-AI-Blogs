---
article_id: c000018ba1f035750668
source_content_hash: 0c2696d47451cf58c10a16ed2c3ab0d16769becc5738a873597b8b64ad738346
source_summary_hash: eabc95e9362cff0be9ea65689ba3a0090ca3eadb3982c38488edbc3eeb9bf417
generated_at: '2026-11-13T10:47:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we take recent conversations from deployment, remove the original assistant
  response from the older model
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:07+00:00'
  input_hash: 473c3196d9311ed09bffc41ba199709a3f95896e87dd5318a89c7b3dce844011
---

# Predicting model behavior before release by simulating deployment

The article proposes Deployment Simulation: regenerating responses with a candidate model in de-identified recent real conversation contexts to estimate post-release frequencies of undesirable behaviors and discover new failure modes. Analyzing about 1.3 million GPT-5 series Thinking conversations across 20 behavior categories, the team reported a median multiplicative prediction error of 1.5x, with GPT-5.4 Thinking predictions pre-registered. The work also explored extending the approach to coding agents via tool simulation and found simulated conversations can reduce the model's tendency to recognize evaluation scenarios.

## Practical use

Offers a pre-release risk assessment method whose frequency predictions can be verified after launch, and a reference for studying real-context coverage, evaluation recognition, and tool environment fidelity.

## Evidence and limitations

Other deployment predictions were mainly retrospective analyses; current experiments cannot reliably measure behaviors rarer than once per 200,000 messages, and the method is limited by environment fidelity, input distribution shifts, and chain-of-thought monitorability, so it cannot replace red-teaming or tail-risk evaluations.

[Source](https://openai.com/index/deployment-simulation)
