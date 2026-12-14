---
article_id: a6ebb163a6c3bf175c39
source_content_hash: 4cff514d2c1790d77afe6a24fa005c0b9c4d0b56067b9dfdd061206dab01a7fa
source_summary_hash: 0ad2520f683a11ef99ee29a940a78734afc6c72eaf61552b6614be873e4f3205
generated_at: '2026-12-14T12:41:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: people make about 70% of the planning decisions but only 20% of the
  execution decisions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:15+00:00'
  input_hash: e19be0164b6765b8f0b6469b72ef822c0bf9539735236c7e300c4cc1272d3460
---

# Agentic coding and persistent returns to expertise

Anthropic analyzed ~400,000 interactive Claude Code sessions (~235,000 users, October 2025–April 2026) with privacy-preserving methods to propose a framework for studying interactive agentic coding. In a typical session, users make about 70% of planning decisions while Claude makes about 80% of execution decisions; higher domain expertise leads Claude to accomplish more per instruction (expert sessions average ~12 actions and 3,200 words of output per prompt vs. ~5 and 600 for novices). Over seven months, debugging sessions fell from 33% to 19% of sessions, average estimated task value rose ~27%, and success rates for coding sessions across major occupations converged toward software engineers' level.

## Practical use

Offers quantitative data on real usage patterns of agentic coding tools, human–AI division of labor, and success rates, useful for assessing how AI coding tools affect knowledge workers across occupations and the relative roles of expertise and coding background; includes methodological details on session classification and success determination.

## Evidence and limitations

Data come only from Claude Code users and exclude non-interactive use; success is judged from transcript classifiers and in-session evidence (git commits, passing tests), so real-world outcomes like actual code usage cannot be measured. Task value estimates are rough freelance-market benchmarks not to be taken as actual dollar amounts, classifier validation at scale was difficult, and findings are preliminary observations where correlation does not prove causation.

[Source](https://www.anthropic.com/research/claude-code-expertise)
