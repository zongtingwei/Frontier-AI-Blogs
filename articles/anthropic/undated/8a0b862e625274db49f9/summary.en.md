---
article_id: 8a0b862e625274db49f9
source_content_hash: 363d19c0ff483d7fb70c84c3f7c5281cb9f8638d06424653044ba0d0b0ae857b
source_summary_hash: 4b6ba9d96886200d490a29ae82801fae98ef2def500680d60b4f9776354521ca
generated_at: '2026-11-13T10:56:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A “council of agents” that includes both Claude and Gemini reviews
  the code from different perspectives
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:56:31+00:00'
  input_hash: e4d478bb2f44f1948509bdfb2315be3f2b3848d23c0459c33d1d9618fc2091b1
---

# How Delivery Hero's agent merges 100+ pull requests a day with Claude

A case study of Delivery Hero's Herogen agent, which unifies model access via Google Cloud and LiteLLM and uses Claude Opus 4.5 as its primary coding model. The agent takes Jira tasks, writes code, and iteratively tests, with code reviewed by multiple models and a final human check before delivery. The company reports the agent merges over 100 pull requests daily—about 9% of total volume—with an 85% task-assignment success rate; the article also covers its use for cross-repository maintenance and Claude Code's role in exploratory development.

## Practical use

Offers practical reference for large engineering organizations designing a unified model gateway, task agents, multi-model review, and human acceptance workflows, especially for cross-repository configuration updates and refactoring.

## Evidence and limitations

Efficiency and success rates are company-reported with no independent evaluation or full task-difficulty distribution provided; merge counts do not equate to code quality, and scaled deployment and follow-up integration features were plans at the time.

[Source](https://claude.com/customers/delivery-hero)
