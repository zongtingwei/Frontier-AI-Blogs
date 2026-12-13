---
article_id: 690d335cc4ac5f096d8c
source_content_hash: 9ca193a01bbf5a94026548ce77a43f379ec45dc5d4f31fce0fa2ef4766835e8d
source_summary_hash: 5b1aa90e3e99bb69e74c7bd6fe7d5f50b1b4c2d48e34aaa62f0639c72361e25d
generated_at: '2026-12-13T12:42:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: processed approximately 19,000 permit emails in the first month of
  production
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:36+00:00'
  input_hash: 59e2fa0849f4badf12e5fc2e0e07c1bc7b6af4298afe6c4a92cc22af066bb929
---

# Freedom Forever automates permit workflows with Claude

US residential solar installer Freedom Forever built a permit automation system on the Claude Agent SDK. Benchmarking multiple frameworks on 8 self-built mock websites, the Claude Agent SDK achieved a 97.5% success rate versus 20–60% for others. In its first production month, the permit email agent processed roughly 19,000 emails with about 71% needing no human intervention, at $0.20–0.35 per run and around two minutes each, and backfilling revealed a backlog of roughly three weeks of unprocessed emails.

## Practical use

Shows an enterprise framework-selection benchmarking methodology (mock sites, multi-round verification, video review) plus deployment details and cost data for third-party website automation, email triage, and file validation, including building internal tools and an agent console with Claude Code.

## Evidence and limitations

The data are company-reported results from an Anthropic customer story, with benchmarks designed by the company and not independently verifiable; success rates, costs, and email volumes reflect that production environment at the time and may not generalize. The single failure being attributed to rate limits from parallel runs is the company's own account.

[Source](https://claude.com/customers/freedom-forever)
