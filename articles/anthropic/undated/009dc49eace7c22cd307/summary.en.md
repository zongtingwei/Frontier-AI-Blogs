---
article_id: 009dc49eace7c22cd307
source_content_hash: 9273ca27e2e5cf3135bbe465b9310d9fb30d12321bb2afc6cadab8132f207bde
source_summary_hash: 46ca453e78f2a501e9d5418946ca4772f95e213dd6b1723a45dff3059c0ccb94
generated_at: '2026-11-13T10:55:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Each agent takes a real piece of the build, writes the code, runs the
  tests
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:19+00:00'
  input_hash: f8bdb15627aab77f8661d53d3664d4b58b61c0c72320f611dd0b31e0ffdc1b1b
---

# How League went all in on Claude in a regulated industry

This interview describes how healthcare software company League uses Claude across R&D, finance, and design. The company self-reports that roughly 98% of its code is written by AI and that product development cycles have been cut in half. The engineering team runs parallel agents through a custom Swarm orchestration layer that handles coding, testing, and pull requests, and has built a system that automatically rewrites prompts based on scores; the interviewee also cites over 60 financial automation workflows, tiered access and connector management, and notes engineers must still review and approve code before it ships.

## Practical use

A useful case study for designing agentic workflows in regulated enterprises, particularly the tiered code review, human approval before deployment, and permission boundary management.

## Evidence and limitations

The efficiency and adoption figures come from a company interview without independent verification, and the interviewee explicitly states no formal controlled evaluation was done before adoption. The case cannot demonstrate general regulatory compliance, medical safety, or clinical benefit.

[Source](https://claude.com/customers/league-qa)
