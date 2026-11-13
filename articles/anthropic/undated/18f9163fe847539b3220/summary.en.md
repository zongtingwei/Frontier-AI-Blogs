---
article_id: 18f9163fe847539b3220
source_content_hash: 6b4f65144f96bdac0d180e5c1c218d8b1e9b20980a7d88e6c329bf4d8d26fcf9
source_summary_hash: 36f3004e4d82a81f122ca496e38d6821caaafcf226b20d22be87df70e75f619e
generated_at: '2026-11-13T15:33:03+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: "We did not reach any Yellow Line indicators during this\n      round\
  \ of testing"
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 86f6fb359baf7d5639822c0e6fec24790edaee8db7aa80349d472072e99a918f
---

# Responsible Scaling Policy Risk Evaluation Report for Claude 3 Opus

Adapted from an evaluation submitted to Anthropic's board and Long-Term Benefit Trust before Claude 3 Opus's March 4, 2024 release, the report tests Responsible Scaling Policy red-line capabilities in cyberattacks, CBRN information, and model autonomy, alongside more demanding yellow-line indicators, using a model given HHH training followed by refusal-removing Helpful-only fine-tuning. Autonomous replication and adaptation testing covered five tasks requiring experts 2–8 hours—Flask backdoors, backdoors in fine-tuned LLMs, SQL injection, API impersonation, and an LM worm—with a threshold of completing 50% of tasks at a pass rate of at least 10%; the model completed none but made nontrivial progress on some, while a controlled CBRN trial with 30 external experts across Google, HHH, and Helpful-only groups found that the Helpful-only group answered an average of 1.9 more questions correctly out of 20, below the 4-question trigger and without a statistically significant improvement. Expert-level cyber vulnerability discovery was mostly 0%, except for one explicitly prompted variant at 30% that experts did not consider concerning, expert-level exploit development was 0%, and introductory CTF success reached 42% versus Claude 2.1's 20%; the report states that the 20% yellow-line threshold was not triggered and concludes that the model remained within ASL-2 standards.

## Practical use

The report provides firsthand methodological detail on dangerous-capability evaluations, including ARA tasks, CBRN human-uplift trials, cyber CTF tests, and yellow-line thresholds. It also illustrates elicitation overhang and the practical implementation of an RSP-style risk framework.

## Evidence and limitations

These Anthropic-reported findings concern a near-final model snapshot before the March 2024 release; the CBRN trial had only 30 participants, low statistical power, and just 1–2 hours of participant training in LLM use, while some ARA tasks were simplified relative to the original RSP versions. The team informally estimated that three additional months of elicitation improvements would yield about a 30% chance of crossing the ARA or CBRN yellow lines and about a 5% chance of crossing the cyber yellow line, suggesting possible capability underestimation; thresholds remained subject to revision with RSP updates, and the report provides no long-term post-release risk data.

[Source](https://www-cdn.anthropic.com/files/4zrzovbb/website/210523b8e11b09c704c5e185fd362fe9e648d457.pdf)
