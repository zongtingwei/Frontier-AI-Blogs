---
article_id: e8b857e8ee7e26563438
source_content_hash: c855872781e0ef645f9a08091db12c041d5df5a89e2b1bcc3b8a8663e6d4fd52
source_summary_hash: cdb1e4079e1184d5ee5e7bcb19ba1066d6aac298acd6f4101320df5f0c0dcd6a
generated_at: '2026-11-19T03:46:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 8,192 Ironwood TPUs reached the target model's benchmark target quality
  in 1.70 minutes
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:47:02+00:00'
  input_hash: 2f07cee7b88a37a54ff032dfa62c2a185da9d78c81eddf907bad5d5c7498ea9f
---

# Google Cloud Publishes MLPerf Training v6.1 Results for TPUs and GPUs

Google Cloud submitted 10 MLPerf Training v6.1 results covering 7th-generation Ironwood TPUs and NVIDIA Blackwell and Blackwell Ultra GPUs, including the newly added agentic RL benchmark. 8,192 Ironwood TPUs reached the pretraining target model quality in 1.70 minutes with 96% scaling efficiency at 4,096 chips; 640 Ironwood TPUs hit the coding benchmark's target accuracy of 0.765 (target 0.69) in 18.02 minutes; and 256 Blackwell Ultra GPUs on A4X Max Instances completed the pretraining benchmark in 31.96 minutes.

## Practical use

Allows comparison of Google Cloud's officially reported performance across accelerator generations for large-scale pretraining and agentic RL, and illustrates scaling efficiency from the co-design of chips, networking, and software in its AI Hypercomputer architecture.

## Evidence and limitations

Results are vendor-submitted MLPerf figures tied to specific benchmark configurations (fixed target models and quality metrics) and do not represent general performance across all workloads. Efficiency and speedup numbers are Google's official reports and should be checked against MLCommons' full published results.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus)
