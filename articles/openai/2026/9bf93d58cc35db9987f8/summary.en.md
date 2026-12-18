---
article_id: 9bf93d58cc35db9987f8
source_content_hash: aadf358a6245e85603e4d03905f2a02b6135b873d5d8c1910da70665a0db93c5
source_summary_hash: 58880a867c45811614a69d18babbf33463061d19bb2b9b0ec6b167920aed99fe
generated_at: '2026-12-18T01:58:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: averaged $0.47 in estimated model costs and about four minutes per
  run
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:23+00:00'
  input_hash: f6a11c265905fc69331e6a367273540f3d37448d439fbe2dcda3c8a7be75e1f7
---

# Asana cuts model costs 76x in browser tests with GPT-6.1 Sol

Asana's StackAI CTO Frank Hidalgo used GPT-6 Astra in Codex to investigate and optimize its browser agent workflow, comparing GPT-6.1 Sol with three other frontier models across 144 test runs. Optimizations included extending caching to browsing history, expanding retained history text to 480,000 characters, and deleting screenshots in batches (accumulating to 20 and keeping only the most recent) rather than step by step. The optimized GPT-6.1 Sol workflow averaged an estimated $0.47 in model costs and about four minutes per run—76x cheaper and 5x faster than the original production Model B (at least $36.21 and about 22.5 minutes), with all runs completing tasks and producing correct answers.

## Practical use

Shows how caching history, adjusting screenshot deletion strategy, and enlarging the history budget can cut browser agent inference costs and improve success rates: GPT-6.1 Sol's correct-answer runs rose from 3 of 18 to all 18 with the larger history budget. The article also demonstrates a process of using AI agents to refactor code in parallel, run experiments, and record reviews via the Command platform, useful as a reference for teams running similar model and workflow comparisons.

## Evidence and limitations

Costs and speed are estimates and averages (3 runs per configuration), and the baseline includes unfinished runs that hit the step limit, making its average only a lower bound. Testing used a single task (collecting 6 fields for each of 32 books from a public demo catalog), results reflect the test environment at the time and may not generalize to all workloads. The research is company-reported and was published in full on Asana's and StackAI's blogs; this is an official blog report.

[Source](https://openai.com/index/asana-browser-agent)
