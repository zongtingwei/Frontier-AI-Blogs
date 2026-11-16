# EdgeBench: Unveiling Scaling Laws of Learning from Real-World Environments

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/b1089ca94b391dda45a7bbcdc6a7a024161107043828aded5c72c10e5a39172b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-07-02

ByteDance Seed introduces EdgeBench, an evaluation suite of 134 real-world ultra-long-horizon tasks spanning six categories (science/ML, software engineering, combinatorial optimization, professional knowledge work, formal mathematics, and interactive games), each supporting at least 12 hours of continuous agent operation, with a dual-loop feedback architecture of a working container plus a hidden judge container. Based on roughly 38,000 hours of agent interaction evaluating five frontier models (Claude Opus 4.8, GPT-5.5, GPT-5.4, GLM-5.1, DeepSeek-V4-Pro), the report finds that aggregate learning curves follow a log-sigmoid scaling law S(t)=Smax/(1+(tmid/t)^β) with an average fit R² of 0.998 across the benchmark; the form holds across task families and longer 28-hour/72-hour horizons, and performance over the first 6.5 hours predicts the next 12 hours. The report proposes a frontier scaling theory to explain the law, measures that agent environmental learning speed roughly doubles every three months, and shows via controlled experiments that continuous experience accumulation beats independent restarts at equal budget (43.0 vs 36.1 at 12 hours) and that 1M context yields sustained multi-point advantages over 200k.

## Practical use

Useful for understanding how to systematically evaluate agents' in-run learning ability in long-horizon environments, build dual-loop benchmarks with hidden evaluation and submission gating, and borrow ablation designs for experience accumulation, context length, and harness continuation mechanisms (/goal, Ralph loop); the publicly released 51 tasks and evaluation framework can be used directly for reproducible environment-learning research.

## Evidence and limitations

The report is self-evaluated by ByteDance Seed, covering only five frontier models and 134 tasks, with 28-hour experiments covering only 80 tasks and 72-hour experiments only 18 tasks; GPT-5.4 was affected by API service interruptions in the latter part of experiments, and some task cells had fewer than three valid runs. The log-sigmoid theory is a sufficient mechanism rather than a universal law and may fail when task graphs have bottlenecks, dispersed midpoints, or heterogeneous speeds; the doubling-every-three-months finding is based on model releases since September 2025 and a fixed 18-task slice.

[Source](https://edge-bench.org/paper.pdf)
