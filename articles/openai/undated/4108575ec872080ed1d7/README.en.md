# OpenAI's Approach to External Red Teaming: Process Design and Practical Lessons

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/74c90c81680caee9b808369d0001318a3d7f936b6c6adecec1560d2aefa1c858.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report describes OpenAI's external red-teaming practices since the 2022 release of DALL-E 2, organized around four goals: discovering new risks, such as GPT-4o voice unintentionally imitating a user's voice; stress-testing mitigations, such as defenses bypassed through "visual synonyms" in DALL-E; incorporating expertise, such as scientists assessing o1's biological protocols and laboratory safety capabilities; and providing independent assessments. It outlines threat-model-based selection of testing domains and participants—including natural sciences, cybersecurity, bias and fairness, and CBRN risks—the tradeoffs in access to model versions ranging from unmitigated prerelease models to deployed systems, instructions and interfaces through APIs, product UIs, or dedicated feedback platforms, and standardized documentation; examples of converting findings into automated evaluations include using DALL-E 3 red-team prompts as seeds for GPT-4-generated synthetic data and classifier training to assess prompt rewriting, and developing quantitative evaluations from GPT-4 findings involving Base64 encoding. It also discusses findings becoming outdated as models evolve, resource costs, psychological harm to participants, information hazards, unfair advantages from early model access, and the growing expertise needed to judge model risks.

## Practical use

Teams planning AI red teaming, evaluation designers, and policymakers can use the report to select domains and participants by threat model, weigh model-access levels, design interfaces and documentation, and turn human findings into reusable automated evaluations using seed prompts with rules or model classifiers. Appendix A provides motivating questions for each testing domain that can directly inform test plans.

## Evidence and limitations

The report draws on OpenAI's own practices and System Card disclosures, and the authors describe the approach as evolving rather than a universal risk-assessment solution; findings concern specific model versions at specific times and may not reflect updated systems. Red teaming also requires externally established thresholds and accountability mechanisms and cannot replace benchmarks, third-party evaluations, or public consultation.

[Source](https://cdn.openai.com/papers/openais-approach-to-external-red-teaming.pdf)
