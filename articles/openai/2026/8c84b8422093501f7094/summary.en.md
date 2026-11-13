---
article_id: 8c84b8422093501f7094
source_content_hash: fe6ab97c31ec342aa39ea84e3faca42be6e39b2b13876652bf65d40a3f9cb1a7
source_summary_hash: ffd9dcaaf8c078234556d8e45a19135f1901035ed28f9d960ea1ec8ecb0b4c15
generated_at: '2026-11-13T10:47:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: performance depends not only on the model, but also on the environment
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:08+00:00'
  input_hash: a928843f70ef2cd292f8c20fad492dfd0181d92c97bee046a4ccc538d695735c
---

# A shared playbook for trustworthy third party evaluations

The article argues that third-party evaluations should first distinguish capability elicitation, safety guardrail testing, and controlled comparisons, then choose harness, tooling, and budget accordingly, since these substantially change agent performance. Reports should disclose tasks, scoring, resource consumption, and validity checks, screening for reward hacking, refusals, data contamination, invalid items, and strategic underperformance. If added budget still raises scores, results should be interpreted as performance under a specific configuration or a capability lower bound, not a capability ceiling.

## Practical use

Offers a checklist framework for designing or reviewing agent evaluations, helping separate model differences from configuration differences and assessing whether safety conclusions match real attacker resource levels.

## Evidence and limitations

The article is OpenAI's methodological proposal, not an established unified standard; cited cases depend on their own tasks, budgets, and harnesses, and cannot be directly extrapolated to other models or deployed environments.

[Source](https://openai.com/index/trustworthy-third-party-evaluations-foundations)
