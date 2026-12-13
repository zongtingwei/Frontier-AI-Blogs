---
article_id: baa862a5a9c2bcbdaa91
source_content_hash: b63656a75cbdc6942081a48780f015284cd4c43993a326aa428763ce32af7e9c
source_summary_hash: b9231ab115997c989f7cc4b62b663fb8c60bbfaee179a7446c04264c9462d962
generated_at: '2026-12-13T12:40:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: higher effort is best for tasks with lots of hidden edge cases
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:12+00:00'
  input_hash: e3bc3da6da98026e0e337983f9138c4596c2a67b27857958e596d74f489a5eab
---

# Using Claude Code: Spending Your Effort

Based on the author's own tests with Opus 5.5 and Fable 5.1 plus analysis of Terminal-Bench 3.0, this guide explains what effort levels actually do: higher effort makes the model do more verification, edge-case testing, and autonomous judgment, at the cost of more tokens and time. The author gives rules of thumb—low effort for brainstorming and quick sketches, medium for routine feature work, high for tasks needing verification or with edge cases (like bug fixes in legacy code), and max for fully autonomous hard problems (like security vulnerability hunting). A suggested workflow: have the model interview you for requirements, implement at low effort, then verify at high effort.

## Practical use

Helps Claude Code users pick effort levels by task type and balance token cost against output quality; the Terminal-Bench 3.0 failure-type analysis and concrete task examples (e.g., html-js-filter improving from 1/5 to 5/5) help judge which tasks merit higher effort.

## Evidence and limitations

Data comes from the author's own internal runs with 5 attempts per task; Fable 5.1 had production safety interventions disabled and no network access for security tasks, and the numbers differ from public leaderboards and release posts. Some examples are toy tasks, and the conclusions are personal experience plus benchmark observations, not controlled research.

[Source](https://claude.dev/blog/spending-your-effort)
