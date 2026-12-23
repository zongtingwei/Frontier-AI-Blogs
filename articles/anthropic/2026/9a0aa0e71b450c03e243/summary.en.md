---
article_id: 9a0aa0e71b450c03e243
source_content_hash: 7bbc3be8766f1af2530e7e4c42e14255768c2abf35b49a0516f86486ea69f7a5
source_summary_hash: 930fa84c9ad0081d259bc84ecb362716277f9cbcca09a31f3a0fdec89b9d4b79
generated_at: '2026-12-23T04:37:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we use failures as one way to decide what needs a person
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T04:38:29+00:00'
  input_hash: cd784844a25854f41e598a4e75a981c3327814aead790b46015435c02b538001
---

# How the Claude Code team thinks about verification

The Claude Code team says roughly 90% of its code is written and reviewed by Claude, with a verification loop enabling many agents to run in parallel. The post details three test types worth investing in: end-to-end tests (hard to game, with clear completion criteria), property tests (using libraries like fast-check, Hypothesis, and proptest to check invariants, idempotence, and round-trip encoding across thousands of generated inputs), and differential testing (comparing old and new system outputs on random inputs or production traffic samples for migrations). Practices include a verify skill stored in the repo's .claude/skills/ folder so Claude runs the app before committing, a 39-item reliability checklist matched by diff triggers to 3–10 checks per change, REVIEW.md read only from the default branch to prevent tampering, a commit gate with off/observe/enforce modes, and periodic review of the reviewer itself using metrics like revert rates and maintainer rejection counts.

## Practical use

Directly reusable criteria for choosing among the three test types: differential testing for migrations (normalizing irrelevant factors like whitespace), property testing for rewrites where specs have drifted from production behavior, and escalating to a human after three failed rounds, converting repeated failures into hooks or CLAUDE.md rules. Teams building agent verification pipelines can follow the post's checklist, REVIEW.md, and commit gate patterns.

## Evidence and limitations

Evidence comes from the Claude Code team's internal practices and internal testing (e.g., an independent scorer improving task success by up to 10 points for structured file generation), i.e., team-reported experience rather than public benchmarks. Other blogs linked in the post are not expanded on, and tool configuration details require the corresponding official documentation.

[Source](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification)
