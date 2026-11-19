# Google Cloud Publishes MLPerf Training v6.1 Results for TPUs and GPUs

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-16

Google Cloud submitted 10 MLPerf Training v6.1 results covering 7th-generation Ironwood TPUs and NVIDIA Blackwell and Blackwell Ultra GPUs, including the newly added agentic RL benchmark. 8,192 Ironwood TPUs reached the pretraining target model quality in 1.70 minutes with 96% scaling efficiency at 4,096 chips; 640 Ironwood TPUs hit the coding benchmark's target accuracy of 0.765 (target 0.69) in 18.02 minutes; and 256 Blackwell Ultra GPUs on A4X Max Instances completed the pretraining benchmark in 31.96 minutes.

## Practical use

Allows comparison of Google Cloud's officially reported performance across accelerator generations for large-scale pretraining and agentic RL, and illustrates scaling efficiency from the co-design of chips, networking, and software in its AI Hypercomputer architecture.

## Evidence and limitations

Results are vendor-submitted MLPerf figures tied to specific benchmark configurations (fixed target models and quality metrics) and do not represent general performance across all workloads. Efficiency and speedup numbers are Google's official reports and should be checked against MLCommons' full published results.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus)
