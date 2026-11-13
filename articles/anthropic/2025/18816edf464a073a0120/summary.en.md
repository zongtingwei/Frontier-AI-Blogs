---
article_id: 18816edf464a073a0120
source_content_hash: 06437e1cee7913a412f89f955ee4d5ef0c11e1fd9073a9c655ac956e355091e7
source_summary_hash: 7cd005d821d5d2e7645eb5d03a4780ba3b88da46a076c410f6b4858b374c9891
generated_at: '2026-11-13T10:46:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: All scores reported use the official OSWorld-Verified framework with
  100 max steps, averaged across 4 runs.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:12+00:00'
  input_hash: f0936db3ce7bbfb74936f4960f1f8896a5a6de01c9715f57247ef2d1c3152fdf
---

# Introducing Claude Sonnet 4.5

The article introduces Claude Sonnet 4.5's capabilities in coding, computer use and long-running tasks, reporting a headline SWE-bench Verified score of 77.2%, an OSWorld score of 61.4%, and observed runs of over 30 hours on complex tasks. Alongside the model come Claude Code checkpoints, API context editing and memory tools, and the Claude Agent SDK for building long-horizon agents; the model ships with ASL-3 safeguards, and the article claims improved alignment behavior and prompt-injection defense.

## Practical use

Useful as a benchmark reference for model selection in coding and computer-use agents, and for appreciating the importance of supporting capabilities like checkpoints, memory, permissions and subagent coordination.

## Evidence and limitations

Scores depend on prompting, reasoning budget, tooling harness and number of runs; the 82.0% high-compute result additionally used parallel attempts and candidate selection. Long-task observations are not a general reliability guarantee, and safety classifiers can still produce false positives.

[Source](https://www.anthropic.com/news/claude-sonnet-4-5)
