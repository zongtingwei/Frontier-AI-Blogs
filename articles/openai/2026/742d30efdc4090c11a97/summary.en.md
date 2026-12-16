---
article_id: 742d30efdc4090c11a97
source_content_hash: 1cf30812dfc863a507a954355f6da1044fbf210a90a7d6ae60046134a49c2150
source_summary_hash: 9894de52d0e1809bb8bb2711cc99cf7532decd4b17d0172064dbd0fc9e8dfc1c
generated_at: '2026-12-16T03:47:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: investigations into security issues used to take an hour or two
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:11+00:00'
  input_hash: c5a91d06c044c197c2c811408ef38d107116035736f6b66635c78ab75aed985f
---

# How Ultrafast cut incident investigation from hours to minutes at OpenAI

OpenAI describes using Codex's high-speed Ultrafast mode for incident response: engineers run Codex to monitor and investigate multiple potential causes in parallel, drawing answers from logs, Slack, and other sources. Data center security architect AJ Trbojevic says security investigations that used to take one to two hours now take about 10 to 15 minutes, sometimes near real time, and Jeff Niu reports most query responses in under 30 seconds. The post also notes that Ultrafast makes engineers more willing to do large refactors, and that persistent Codex threads can be used for daily scheduling and message reminders.

## Practical use

Offers concrete workflow examples of how OpenAI applies a low-latency AI agent to incident response, security investigations, and daily assistance, useful as a reference for designing low-latency AI collaboration processes.

## Evidence and limitations

These are OpenAI's self-reported internal use cases and employees' personal impressions, with efficiency figures from the official blog and no third-party verification; the specific model, metric definitions, and applicable environments are not detailed.

[Source](https://openai.com/index/openai-cut-incident-investigation)
