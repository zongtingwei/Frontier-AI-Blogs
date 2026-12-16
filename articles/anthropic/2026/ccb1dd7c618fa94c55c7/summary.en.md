---
article_id: ccb1dd7c618fa94c55c7
source_content_hash: 0f6b6350c6a00d41becc92538265b9bb85ca2055dded501979db4e3e17a92d11
source_summary_hash: 2c5473be96130b0ca4f7d7d1adf46d4ad44f8b7e436077b9412359147fafdbf8
generated_at: '2026-12-16T04:07:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: By October 2026, our most-used internal agent platform had about 43,000
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:08:53+00:00'
  input_hash: ad06423bd06055b9e7d2d532d11967986008066d0977756098c4d46c1b32e620
---

# Evidence from scaling agents at Anthropic

A December 2026 Anthropic report summarizes roughly eight months of internal use of Claude agent teams. As of October 2026, the most-used internal agent platform ran about 43,000 concurrent agents—far more than the roughly 5,300 employees—with about three-quarters of agents working in teams of 10 or more. Estimated time requirements shifted markedly: tasks needing more than one person-week rose from about 4% of agent output tokens in March to about 70% in October, and open-ended tasks in successful human-involved sessions rose from 5% to 41%. The report introduces a "team-size factor" (λ, fitted via T(N)=W/Nλ) measuring speedup from larger teams: across 14 internal tests it ranged from 0.38 to 0.91; in a training-step acceleration test, 20 agents achieved the final speedup of a 5-agent team (~1.5x) in about half the time. In an antibody-design test (scored by a structure-prediction model, not wet-lab experiments), a 100-agent team matched the 10-agent team's final score in about half the time, giving a factor of about 0.3; in a microscope-operation test, hardware availability limited gains for larger teams. On safety, the report describes traceable identities, sandboxing, gateways, and domain isolation, and notes that oversight burden grows with team size.

## Practical use

Provides quantitative methods for measuring large-scale agent teams (the team-size factor and its fitting), real-world usage scale and task-complexity trends inside a company, and the boundary conditions for trading time for parallel division of labor beyond raw model capability—useful for designing and managing multi-agent collaboration.

## Evidence and limitations

Data are mainly Anthropic's internally self-reported observations and controlled tests; time and difficulty estimates were automatically rated by Claude Sonnet 5.5, which the report itself calls an imperfect metric. The drug-design scores come from a structure-prediction model rather than lab validation, the open-ended research results are not peer-reviewed, and team size, model versions, and software changed simultaneously, making it hard to attribute research acceleration to any single factor.

[Source](https://assets.claude.com/0cc541ea7ca88ae952caee54060fba473d45947d.pdf)
