---
article_id: 4c9c2f788cfedfab4c17
source_content_hash: 52a4ca4e183f45b1fac7edd8559d7afd7cb25d747a74c36216737c94d69129f9
source_summary_hash: 9244e303b0bfc64eb734827152647b42aeb85a51f5b5763135452fe1ffd4efbf
generated_at: '2026-11-13T10:51:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We felt it’d be helpful to share the specific issues we ran into, and
  how we solved them.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:54+00:00'
  input_hash: 03d0d95a065b46f939262571209b5a85bb23272b6a8808d8495f2da781dcc72d
---

# Scaling Kubernetes to 2,500 nodes

The article recounts failures OpenAI encountered while scaling a Kubernetes cluster on Azure beyond 2,500 nodes, including etcd latency and capacity limits, overly frequent monitoring polling, DNS hotspots, image pull blocking, and ARP cache exhaustion. The team improved stability via local SSDs, reduced polling frequency, isolating event storage, and adjusting scheduling and image configuration, and added large-scale deletion protection for autoscaling. The team reported the cluster had run roughly three months without incidents at the time.

## Practical use

Provides a concrete case from symptom localization to root-cause fixes, applicable to capacity planning, monitoring design, and failure containment in compute clusters.

## Evidence and limitations

The experience reflects the Kubernetes, Docker, and Azure environments of the time; some configuration examples are missing from the given text, and the performance and stability results cannot be directly generalized to other deployments.

[Source](https://openai.com/index/scaling-kubernetes-to-2500-nodes)
