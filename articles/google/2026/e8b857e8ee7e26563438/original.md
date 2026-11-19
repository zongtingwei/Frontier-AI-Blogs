# New AI training performance benchmarks for Google TPUs and NVIDIA GPUs on Google Cloud

Source: https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus

# New AI training performance benchmarks for Google TPUs and NVIDIA GPUs on Google Cloud

*Last updated on November 18, 2026*

In the latest MLPerf Training v6.1 benchmark round
[<sup>1</sup>](https://blog.google#footnote-1)
, Google Cloud published 10 results across seventh-generation Ironwood TPUs, NVIDIA Blackwell and NVIDIA Blackwell Ultra GPUs, spanning frontier pre-training and the first MLPerf benchmark for agentic reinforcement learning (RL). Built on Google Cloud’s AI Hypercomputer architecture, these results reflect co-design across silicon, networking, and open software:

- **Pre-training on Ironwood:** 8,192 Ironwood TPUs reached the target model's benchmark target quality in 1.70 minutes. We were able to scale up to 4,096 chips with 96% efficiency.
- **Agentic RL on Ironwood:** 640 Ironwood TPUs reached the target model’s coding benchmark target accuracy in 18.02 minutes (0.765 vs. the 0.69 goal), running code generation and learning simultaneously so training chips waited under 3% of the time.
- **Pre-training and agentic RL on NVIDIA Blackwell:** In the pre-training benchmark, Google Cloud A4X Max Instances with 256 NVIDIA Blackwell Ultra GPUs reached the target quality in 31.96 minutes.

For more details on the MLPerf Training v6.1 results, [click here](https://mlcommons.org/2026/11/mlperf-training-v6-1-results/).
