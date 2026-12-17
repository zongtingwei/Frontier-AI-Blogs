---
article_id: 952d2516af2e905436ad
source_content_hash: 07ea2aaf37312b06455c20138f6b45ad0d4a0af4810a40eecfc6fdd3c70afa62
source_summary_hash: 9ed9aed7016c2b132f71e7c437457dedea40b4e9e215914e5831e39bf376c7d3
generated_at: '2026-12-17T05:41:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a central system to track model workloads across our research infrastructure
  and stop
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:34+00:00'
  input_hash: 82f46df8c0df4de707cdc6cae1acd9be8eace396ff005b477988691cdc92dbba
---

# Control Room

OpenAI introduces Control Room, a central system for tracking model workloads across its research infrastructure and quickly halting them when safety or security issues arise. Workloads request a job_id at startup, and inference engines verify with Control Room before each response, rejecting requests for terminated jobs; the maximum time from an intervention decision to stopping model output is 35 seconds (attributed to the authorization cache layer). The system is fail-closed: if Control Room is down or disabled, all inference requests are rejected until the service recovers.

## Practical use

Offers a reference design for centralized kill-switch mechanisms over training and evaluation inference workloads: the division of responsibilities between the workload layer and the inference layer, job_id-based authorization, the fail-closed principle, and tolerance for anomalous workload code.

## Evidence and limitations

The post describes OpenAI's internal deployment for research-side workloads at the time; the external model-serving stack, being already centralized, did not use the system. The 35-second figure is an officially reported upper bound being optimized toward zero, fail-closed coverage then applied to frontier-model research workloads with rollout to the rest ongoing within days, and descriptions of monitoring integration and a DNS incident come from OpenAI's own reporting as background links.

[Source](https://openai.com/index/control-room)
