---
article_id: 4108575ec872080ed1d7
source_content_hash: 2b232bf088708e0233a1aa4187b6d9c5141cdf3e5bc5ffcf39cf25c896cdd6d4
source_summary_hash: ccb0258b78b42ddf40fdf8c7776ec2ea39a4ce6bbae1422853f60270a1eb303e
generated_at: '2026-11-13T15:31:47+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we have found that red teaming helps achieve four goals
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 9906208053b13fed179b49948e52cd0c94248b4acb40905ac6c6515240c1118e
---

# OpenAI's Approach to External Red Teaming: Process Design and Practical Lessons

The report describes OpenAI's external red-teaming practices since the 2022 release of DALL-E 2, organized around four goals: discovering new risks, such as GPT-4o voice unintentionally imitating a user's voice; stress-testing mitigations, such as defenses bypassed through "visual synonyms" in DALL-E; incorporating expertise, such as scientists assessing o1's biological protocols and laboratory safety capabilities; and providing independent assessments. It outlines threat-model-based selection of testing domains and participants—including natural sciences, cybersecurity, bias and fairness, and CBRN risks—the tradeoffs in access to model versions ranging from unmitigated prerelease models to deployed systems, instructions and interfaces through APIs, product UIs, or dedicated feedback platforms, and standardized documentation; examples of converting findings into automated evaluations include using DALL-E 3 red-team prompts as seeds for GPT-4-generated synthetic data and classifier training to assess prompt rewriting, and developing quantitative evaluations from GPT-4 findings involving Base64 encoding. It also discusses findings becoming outdated as models evolve, resource costs, psychological harm to participants, information hazards, unfair advantages from early model access, and the growing expertise needed to judge model risks.

## Practical use

Teams planning AI red teaming, evaluation designers, and policymakers can use the report to select domains and participants by threat model, weigh model-access levels, design interfaces and documentation, and turn human findings into reusable automated evaluations using seed prompts with rules or model classifiers. Appendix A provides motivating questions for each testing domain that can directly inform test plans.

## Evidence and limitations

The report draws on OpenAI's own practices and System Card disclosures, and the authors describe the approach as evolving rather than a universal risk-assessment solution; findings concern specific model versions at specific times and may not reflect updated systems. Red teaming also requires externally established thresholds and accountability mechanisms and cannot replace benchmarks, third-party evaluations, or public consultation.

[Source](https://cdn.openai.com/papers/openais-approach-to-external-red-teaming.pdf)
