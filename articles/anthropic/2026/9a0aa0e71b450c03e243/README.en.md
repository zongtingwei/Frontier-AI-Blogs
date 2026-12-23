# How the Claude Code team thinks about verification

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-16

The Claude Code team says roughly 90% of its code is written and reviewed by Claude, with a verification loop enabling many agents to run in parallel. The post details three test types worth investing in: end-to-end tests (hard to game, with clear completion criteria), property tests (using libraries like fast-check, Hypothesis, and proptest to check invariants, idempotence, and round-trip encoding across thousands of generated inputs), and differential testing (comparing old and new system outputs on random inputs or production traffic samples for migrations). Practices include a verify skill stored in the repo's .claude/skills/ folder so Claude runs the app before committing, a 39-item reliability checklist matched by diff triggers to 3–10 checks per change, REVIEW.md read only from the default branch to prevent tampering, a commit gate with off/observe/enforce modes, and periodic review of the reviewer itself using metrics like revert rates and maintainer rejection counts.

## Practical use

Directly reusable criteria for choosing among the three test types: differential testing for migrations (normalizing irrelevant factors like whitespace), property testing for rewrites where specs have drifted from production behavior, and escalating to a human after three failed rounds, converting repeated failures into hooks or CLAUDE.md rules. Teams building agent verification pipelines can follow the post's checklist, REVIEW.md, and commit gate patterns.

## Evidence and limitations

Evidence comes from the Claude Code team's internal practices and internal testing (e.g., an independent scorer improving task success by up to 10 points for structured file generation), i.e., team-reported experience rather than public benchmarks. Other blogs linked in the post are not expanded on, and tool configuration details require the corresponding official documentation.

[Source](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification)
