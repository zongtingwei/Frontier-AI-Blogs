---
article_id: 13225fd2d35747347372
source_content_hash: 8b4f8048b3643caaf8bfa45f509fde5b5059eef322045b9640d3987c673a0804
source_summary_hash: d2f98d28d55ab3c0abe4c4345a44a2a7218a955f5763dc9f53625bd6c6ee5271
generated_at: '2026-11-13T10:44:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Fold subagents into the main agent one at a time by turning each one’s
  prompts into skills
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: 8d5bf7458160cd64cd6be45cad0fd373014696bf28d10800cd16529856e872fc
---

# Building agents: When to fold subagents into your main agent loop

Drawing on enterprise deployment experience, the article recommends gradually folding routing, planning, and domain subagents that share context and are frequently chained into the main loop, using on-demand loading of skills and tools to reduce information handoff loss, cost, and latency. Migration should first establish end-to-end evaluations, then merge one subagent at a time and check changes on specific tasks. Cases where context bloat degrades performance, independent parallel processing is needed, or tools and instructions conflict can still retain subagents, with clear team ownership of skills, tools, and overall quality.

## Practical use

Offers an actionable method for architectural migration: draw boundaries by context dependency and decide on merging using repeatedly run task-completion evaluations, rather than mechanically splitting by organizational department.

## Evidence and limitations

The advice is based on a subset of enterprise deployments and examples, with no unified controlled study at scale. Speed gains cannot be universally extrapolated, and merging may also break previously passing business workflows.

[Source](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)
