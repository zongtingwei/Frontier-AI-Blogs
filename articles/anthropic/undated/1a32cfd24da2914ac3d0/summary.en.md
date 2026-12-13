---
article_id: 1a32cfd24da2914ac3d0
source_content_hash: 5539d9ac2d58c3bafcd4f14dd192d5b437a93e06f69d3b6e00603501cb460b5c
source_summary_hash: 237d0eff6793dc19814930bdb95bb8b176aac306e63ca098fdf6f68446122a27
generated_at: '2026-12-13T12:43:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a self-learning development system that takes a brainstorm idea through
  a subagent pipeline
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:43+00:00'
  input_hash: 1b93810a208f71c84f6a472c58045c787a2e8dabbc0c157af4d86843e3a396ef
---

# A Twilio PM on building a self-learning development platform with Claude Code

Michael Carpenter, Director of Product for Twilio Programmable Voice, independently built Feature Factory with Claude Code in 51 days: a self-learning system that turns ideas into specs, tests, code, and docs via a subagent pipeline (architect, spec, test, develop, review, document). Hooks capture error experience and custom skills accumulate domain knowledge; a self-service IVR reportedly shrank from multiple iterations to about 5 minutes, and an AI voice ordering agent to about 10 minutes. He uses a four-tier risk model (fully automated read-only queries up to never autonomous for resource deletion) and packages accumulated knowledge as a Claude Code plugin.

## Practical use

Shows how a single person in a non-engineering role can organize production-grade development with Claude Code, including CLAUDE.md conventions, knowledge-capture flywheel design, risk-tiered authorization, phased transition from manual approval to headless runs, and the practice of prompt fixes before adding infrastructure.

## Evidence and limitations

The content is a Twilio customer Q&A and personal self-report; efficiency figures (5-minute IVR, 10-minute voice agent, 1000+ commits in 90 days) are self-reported and unverified. Its domain knowledge and plugin effectiveness are based on the Twilio platform and may not apply elsewhere.

[Source](https://claude.com/customers/twilio-qa)
