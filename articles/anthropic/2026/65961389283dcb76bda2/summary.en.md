---
article_id: 65961389283dcb76bda2
source_content_hash: f5e3bf7c046b5c29fec2e0a225b7432e08fcd68748894f1ab17b3f4cccc93a00
source_summary_hash: 935abe8ca43c6694682e7dc420cd0bff0a72563a853d879af1be9b59bb59514f
generated_at: '2026-11-13T10:47:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: When Claude Fable 5 ran the eval, the model achieved 72.9% at Max effort
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: 5bb36a39d8279c5f636a7f145b86953bed7e8334a928f5f5f38b90c2891964ec
---

# Working at the frontier: How Cursor knew Claude Fable 5 was ready for the hardest 1% of problems

Cursor used its self-built CursorBench to test real engineering scenarios such as vague prompts and mislocated problems, reporting Claude Fable 5 scored 72.9% at the Max effort setting. Engineer Nate Schmidt, combining personal workflows and a flight simulator experiment, judged the model better at planning around overall goals, gathering feedback, and adjusting plans. The team accordingly assigned it to hard problems and refactors while lighter models handle routine work.

## Practical use

A reference for designing benchmarks closer to real development: simultaneously checking intent understanding, root-cause identification, fix verification, and the time and actions needed to solve hard problems.

## Evidence and limitations

Benchmark results are limited to CursorBench and the specified setting, and the personal simulator experiment is not a controlled comparison; the headline "hardest 1%" does not imply statistical coverage, and multi-day to multi-week unattended runs remain planned experiments.

[Source](https://claude.com/resources/articles/working-at-the-frontier-cursor)
