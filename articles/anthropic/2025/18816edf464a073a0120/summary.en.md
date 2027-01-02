---
article_id: 18816edf464a073a0120
source_content_hash: 63ead31c5a08593d645165b7cc72ecc4dd93794feb128bac2441cff918810f8e
source_summary_hash: b9884d7969eccfd9ea6f0fae8e6fbdacb6fdc12e9e05d63e8e00e85df2fc80b3
generated_at: '2027-01-02T14:28:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: maintaining focus for more than 30 hours on complex, multi-step tasks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2027-01-02T14:29:37+00:00'
  input_hash: 1315995167ee877eb4c2dc58b2620979c7ce5dd527fe8b5c37b33428dd83e8ec
---

# Introducing Claude Sonnet 4.5

Anthropic introduces Claude Sonnet 4.5, described officially as its strongest model for coding and building complex agents. Reported results include 77.2% on SWE-bench Verified (average of 10 runs, 200K thinking budget; 82.0% with high-compute setup), 61.4% on OSWorld computer-use tasks, and observed focus on complex multi-step tasks for over 30 hours. Accompanying releases include Claude Code checkpoints and a VS Code extension, API context editing and memory tools, in-app code execution and file creation, and the Claude Agent SDK built on Claude Code infrastructure.

## Practical use

Helps developers understand the model's specific benchmark scores and test configurations (including scaffolding, sampling counts, and prompt additions), plus the product updates and Agent SDK released alongside, to evaluate whether to upgrade and use the SDK for building their own agents.

## Evidence and limitations

The benchmark figures are official or third-party leaderboard (e.g., Vals AI) self-reported results with specific scaffolding and prompt-addition setups, and real-world performance varies by task. The model runs under ASL-3 safeguards where CBRN classifiers may false-positive on benign content, and "Imagine with Claude" is a five-day limited research preview for Max subscribers.

[Source](https://www.anthropic.com/news/claude-sonnet-4-5)
