---
article_id: 5404a2a01c6725f37668
source_content_hash: a340574c7896babc5ef1c7cb6a27644416a39e17a404f9d435fc3edade600f23
source_summary_hash: 034234512df8b632f1ef3d584a98f411a5232721b401013337ff4c7a7694dc94
generated_at: '2026-12-13T12:43:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a natural language task goes in, a validated pull request comes out
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:34+00:00'
  input_hash: 422b73264807b5aefa9a1c22b87f0bd82c7819905e036f0aee0d63539841f577
---

# How CircleCI built a code validation agent with Claude

This case study describes how CircleCI used the Claude Agent SDK to build Chunk, an autonomous AI agent that identifies and fixes CI/CD maintenance issues. Chunk operates in a closed loop: it takes a natural-language task, generates a fix, validates it via CircleCI pipelines, retries on failure, and outputs a pull request that has passed CI verification. The blog reports Smarter Testing cuts average test time by 75% (up to 97%), 90% of engineering teams use Claude Code with daily usage growing 9x, over 80% of tasks are auto-triggered, and one large enterprise customer's analysis time dropped from 14 hours to 18 minutes.

## Practical use

Shows how to build a sandbox using build environment information already present in CI config, treat pipeline validation as trust for automated fixes, and quickly integrate dev tools with the Claude Agent SDK and MCP; the metrics serve as a reference baseline for evaluating autonomous maintenance agents.

## Evidence and limitations

The data comes from a single customer case self-reported by CircleCI, with no independent evaluation or third-party verification; company-reported efficiency gains reflect their specific context and adoption pattern and may not generalize to other teams.

[Source](https://claude.com/customers/circleci)
