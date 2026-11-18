---
article_id: e8b857e8ee7e26563438
source_content_hash: 8adbf3daa3559285e3f90857f6a6b69020f2e49c6ddf2f07931250f9aab2015e
source_summary_hash: c7c1bdd19865d9ddb4c1f8b943e358619673608deb8585d34acf4b7e132e3480
generated_at: '2026-11-18T03:09:37+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Google Cloud published 10 results across seventh-generation Ironwood
  TPUs and NVIDIA Grace Blackwell GPUs
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-18T03:09:37+00:00'
  input_hash: 0dbcbadd015786fab70b09f4fd2f617e205e302c729d9440c2ff419c4523f65c
---

# MLPerf Training v6.1 Results for Google TPUs and GPUs

Google Cloud reported 10 MLPerf Training v6.1 submissions covering seventh-generation Ironwood TPUs, NVIDIA Grace Blackwell GPUs, frontier pre-training, and the first agentic reinforcement learning benchmark. A total of 8,192 Ironwood TPUs reached the pre-training target quality in 1.70 minutes, with 96% scaling efficiency at 4,096 chips; 640 Ironwood TPUs reached the coding target accuracy in 18.02 minutes, scoring 0.765 against a 0.69 goal while training chips waited less than 3% of the time. Separately, 256 GB300 GPUs reached the pre-training target quality in 31.96 minutes, alongside five A4X and A4X Max agentic reinforcement learning submissions.

## Practical use

Provides concrete reference points for comparing time to target, scaling efficiency, and training idle time across chips, scales, and workloads on the AI Hypercomputer architecture.

## Evidence and limitations

The results apply only to the specified MLPerf Training v6.1 models, quality or accuracy targets, and configurations at the time. They do not establish performance or cost for other models or production workloads, and the article provides no independent replication.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus)
