---
article_id: 85741d10541ff001af0d
source_content_hash: f23a3d039453ebbd65bbd58f7828602fe241a7c0b063df7498e130e4512d6d95
source_summary_hash: 295b9b13598d7f8fd2d9ef27cafa819eb15583eeb4428d79cebee9715774905e
generated_at: '2026-11-13T10:49:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We develop three agents that autonomously perform alignment auditing
  tasks.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:12+00:00'
  input_hash: ae3eab2e5d16e6f88170e9d7bc8026a981b31723dc70126e66306ac0a1dc7704
---

# Building and evaluating alignment auditing agents

The research builds three types of agents—investigation, behavioral evaluation, and breadth-first red-teaming—and tests them on models with deliberately planted alignment issues. In a more realistic open-ended investigation setting, the investigation agent succeeded 13% of the time, rising to 42% when aggregating multiple investigations and continuing verification; the evaluation agent correctly distinguished models with specified behaviors from baselines in 88% of runs, and breadth-first red-teaming found seven of ten planted behaviors. The tools were also applied to audits of real models but still require human review and guidance.

## Practical use

Provides reusable task decomposition, known-defect test environments, and tool-ablation ideas for automated safety auditing, revealing the roles of semantic search, interpretability tools, and aggregating multiple investigations.

## Evidence and limitations

Main quantitative results come from artificially planted issues, and some environments served for both development and testing. Agents tend to fixate on early hypotheses, miss subtle behaviors, and lose investigation state, so success rates should not be read as coverage of real-world risk.

[Source](https://alignment.anthropic.com/2025/automated-auditing)
