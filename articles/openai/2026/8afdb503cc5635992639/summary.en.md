---
article_id: 8afdb503cc5635992639
source_content_hash: c882ac086f07f7ff9d038b29f9b4c16f524ddc81926fb2e0d4819703241a6712
source_summary_hash: f2f83d0ed91c05d1d2ae7ce2686e84a3a6993c6a6749060864d5695da541c2ff
generated_at: '2026-11-13T10:48:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: They bring many of the strengths of GPT‑5.4 to faster, more efficient
  models designed for high-volume workloads.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:51+00:00'
  input_hash: 45278d3dcf536133245ba3127eb40221b605c6caa132582a0c40fb47db942316
---

# Introducing GPT-5.4 mini and nano

The article introduces GPT-5.4 mini and nano, small models for high-throughput, low-latency tasks: mini focuses on coding, multimodal understanding, and tool use, while nano targets classification, extraction, ranking, and simpler assistant tasks. Official benchmarks show mini approaching GPT-5.4 on some coding and computer-use benchmarks, with more than a 2x speedup over GPT-5 mini. The article also describes orchestration where a large model plans and small models execute subtasks, plus availability, context limits, and pricing at launch.

## Practical use

Provides a reference for splitting work across models and budgeting costs, letting readers pick a model for assistant tasks using per-benchmark results in coding, UI operation, and long context.

## Evidence and limitations

Benchmarks did not use identical reasoning effort settings; latency figures come from offline simulation based on production behavior and may differ in reality. Some long-context metrics still show large gaps, and pricing and availability reflect launch-time information only.

[Source](https://openai.com/index/introducing-gpt-5-4-mini-and-nano)
