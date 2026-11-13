---
article_id: 9cf289b414fdf955889f
source_content_hash: 57a5490a32832f8e1dead65dfb672270c9d97e17eed4b758cb09200aa8a69af9
source_summary_hash: 5bf134c0baf060c2187a529be1196635e18e0b81b0c37b545a21ba7860d836af
generated_at: '2026-11-13T10:50:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Deliberative alignment training uses a combination of process- and
  outcome-based supervision
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: f11b982664ef7046dc841c830b009f41c2770d048c3e4282913a4795d8dc8613
---

# Deliberative alignment: reasoning enables safer language models

The article proposes deliberative alignment, in which reasoning models directly learn human-written safety specifications and reason about their application before answering. The method first does supervised fine-tuning on chain-of-thought data citing the specifications, then reinforcement learning with a specification-accessible reward model, with no human-labeled answers; OpenAI reported o1 reduces both harmful responses and false refusals of benign requests across safety benchmarks and shows out-of-distribution generalization.

## Practical use

A methodological reference for studying specification-driven alignment training, especially for analyzing how synthetic data, process supervision, and outcome rewards jointly shape safety boundaries.

## Evidence and limitations

Results mainly measure specification adherence and jailbreak robustness on selected benchmarks and do not prove comprehensive safety; needing no human-labeled answers does not mean no human-written specifications, and growing capability may still expand potential risks.

[Source](https://openai.com/index/deliberative-alignment)
