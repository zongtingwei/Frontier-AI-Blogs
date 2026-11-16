---
article_id: b58bdbd9fa117bbf1423
source_content_hash: 4967bc8fef38b64285f62517ec5287ae233153f6313d8eb94e98fdb46768536a
source_summary_hash: e35e54d2f6602eea071caed74b1f63f51271ccea1c3234de7b547e359ad1c311
generated_at: '2026-11-16T15:49:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: roughly 38,000 hours of agent interaction with the environment across
  134 real world tasks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 4eab485fa30dea4a6b37b6d435bd4e9a393341169f1e80d3727a85a5a512b8fc
---

# EdgeBench: Unveiling Scaling Laws of Learning from Real-World Environments

ByteDance Seed introduces EdgeBench, an evaluation suite of 134 real-world ultra-long-horizon tasks spanning six categories (science/ML, software engineering, combinatorial optimization, professional knowledge work, formal mathematics, and interactive games), each supporting at least 12 hours of continuous agent operation, with a dual-loop feedback architecture of a working container plus a hidden judge container. Based on roughly 38,000 hours of agent interaction evaluating five frontier models (Claude Opus 4.8, GPT-5.5, GPT-5.4, GLM-5.1, DeepSeek-V4-Pro), the report finds that aggregate learning curves follow a log-sigmoid scaling law S(t)=Smax/(1+(tmid/t)^β) with an average fit R² of 0.998 across the benchmark; the form holds across task families and longer 28-hour/72-hour horizons, and performance over the first 6.5 hours predicts the next 12 hours. The report proposes a frontier scaling theory to explain the law, measures that agent environmental learning speed roughly doubles every three months, and shows via controlled experiments that continuous experience accumulation beats independent restarts at equal budget (43.0 vs 36.1 at 12 hours) and that 1M context yields sustained multi-point advantages over 200k.

## Practical use

Useful for understanding how to systematically evaluate agents' in-run learning ability in long-horizon environments, build dual-loop benchmarks with hidden evaluation and submission gating, and borrow ablation designs for experience accumulation, context length, and harness continuation mechanisms (/goal, Ralph loop); the publicly released 51 tasks and evaluation framework can be used directly for reproducible environment-learning research.

## Evidence and limitations

The report is self-evaluated by ByteDance Seed, covering only five frontier models and 134 tasks, with 28-hour experiments covering only 80 tasks and 72-hour experiments only 18 tasks; GPT-5.4 was affected by API service interruptions in the latter part of experiments, and some task cells had fewer than three valid runs. The log-sigmoid theory is a sufficient mechanism rather than a universal law and may fail when task graphs have bottlenecks, dispersed midpoints, or heterogeneous speeds; the doubling-every-three-months finding is based on model releases since September 2025 and a fixed 18-task slice.

[Source](https://edge-bench.org/paper.pdf)
