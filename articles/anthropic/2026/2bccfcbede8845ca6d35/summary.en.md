---
article_id: 2bccfcbede8845ca6d35
source_content_hash: 1c2e87ac7fa883e432a2db272393a5f129d4698506c2f51412568d63634b92d2
source_summary_hash: ff177493054d8bc99703954029cddcd415e3d6fc92567b1b2eeaacf4af7ddaf0
generated_at: '2026-12-13T12:40:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: time to a typeable page on a fresh load of claude.ai went from 3.1
  seconds to 0.55
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:15+00:00'
  input_hash: e3c521609ed74533cdb6fc33d246989213a9d044b5e59c9ab1be0cb19523beae
---

# How we made claude.ai 3x faster in two weeks

In a two-week August sprint, Anthropic made core claude.ai and desktop experiences about 3x faster by focusing on four user journeys accounting for 95% of activity. At the 75th percentile, time to a typeable first screen dropped from 3.1s to 0.55s, Claude Code session startup from 0.8s to 0.3s, and Claude Cowork cloud session load from 2.6s to 0.73s (real-user monitoring comparing August 13 vs August 27). Using a single Slack channel with Claude Tag (an internal research model roughly equivalent to Opus 5.5), the team located bottlenecks, built benchmarks, landed over 3,000 changes with no customer-visible incidents; key methods were deterministic benchmarks (Valgrind instruction counts, React commits, layout shifts) locked by a CI ratchet, human oversight of taste and direction, and feature flags with progressive rollout for risky changes.

## Practical use

Shows how to replace noisy wall-clock timing with deterministic lab metrics (instruction counts, style recalcs, DOM changes, frame budgets) to drive optimization, and how to embed AI agents in engineering workflows with guardrails, human approval, and progressive rollout—useful for similar frontend performance sprints and agent collaboration workflows.

## Evidence and limitations

Data is Anthropic's self-reported product performance and internal practice, based on p75 real-user monitoring (Aug 13 vs Aug 27 comparison) and lab benchmarks, with no year given. The speedup figures and saved user-hours are team estimates, and results depend on their specific codebase and toolchain, so gains may not transfer.

[Source](https://claude.dev/blog/how-we-made-claude-ai-faster)
