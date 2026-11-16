---
article_id: f53ccaadc6eb26e56116
source_content_hash: ae06c77876b232bfed9cb15cf7b9568b50fe58cea0178a4ee27887677bc29616
source_summary_hash: 32535ee80d1064d62c0920abdd658682dc477315f7e50d355f4c808c1ddbdb15
generated_at: '2026-11-16T13:13:29+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Our second-generation Tensor Processing Units (TPUs) are coming to
  Google Cloud
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:29+00:00'
  input_hash: b80dc6956d8e4fb77954354844304a333268bcec3860c8e16acdcc83136651cd
---

# Second-Generation Google Cloud TPUs for Training and Inference

The blog announces that second-generation Tensor Processing Units were coming to Google Cloud for both machine-learning training and inference, initially through Google Compute Engine. Each TPU device was reported to deliver up to 180 teraflops, while a pod of 64 TPUs could provide up to 11.5 petaflops; Google also reported that a large translation model moved from a full day on 32 GPUs to an afternoon at the same accuracy using one eighth of a TPU pod. Cloud TPUs supported TensorFlow, mixed CPU/GPU use, and a planned TensorFlow Research Cloud allocation of 1,000 free Cloud TPUs for researchers.

## Practical use

The announcement can help readers examine the historical design of cloud accelerators for training, inference, batch processing, and production deployment, including TPU pods, TensorFlow interfaces, and research-compute access.

## Evidence and limitations

Performance and training-time figures are Google’s own reports without full experimental configuration, cost, model-size details, or independent replication. The availability of Cloud TPU, the Alpha program, and the research cloud was described at that time and should not be treated as current service status.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-offer-tpus-machine-learning)
