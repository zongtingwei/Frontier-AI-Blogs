# MLPerf Training v6.1 Results for Google TPUs and GPUs

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-16

Google Cloud reported 10 MLPerf Training v6.1 submissions covering seventh-generation Ironwood TPUs, NVIDIA Grace Blackwell GPUs, frontier pre-training, and the first agentic reinforcement learning benchmark. A total of 8,192 Ironwood TPUs reached the pre-training target quality in 1.70 minutes, with 96% scaling efficiency at 4,096 chips; 640 Ironwood TPUs reached the coding target accuracy in 18.02 minutes, scoring 0.765 against a 0.69 goal while training chips waited less than 3% of the time. Separately, 256 GB300 GPUs reached the pre-training target quality in 31.96 minutes, alongside five A4X and A4X Max agentic reinforcement learning submissions.

## Practical use

Provides concrete reference points for comparing time to target, scaling efficiency, and training idle time across chips, scales, and workloads on the AI Hypercomputer architecture.

## Evidence and limitations

The results apply only to the specified MLPerf Training v6.1 models, quality or accuracy targets, and configurations at the time. They do not establish performance or cost for other models or production workloads, and the article provides no independent replication.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus)
