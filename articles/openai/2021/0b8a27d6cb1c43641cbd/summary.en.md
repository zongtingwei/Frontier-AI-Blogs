---
article_id: 0b8a27d6cb1c43641cbd
source_content_hash: 31c7f15dc0c3b9a92635b9a122763db4970dbc7f6aba71dacc65e72c5e911aa0
source_summary_hash: 3ada838ed6b49a003d973cc8d5b1493c8e7457cf9f8dfb1a689cf09baac9df22
generated_at: '2026-11-13T10:50:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A large machine learning job spans many nodes and runs most efficiently
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:54+00:00'
  input_hash: 8561e213736d619745f06905eafc3fe328d5af911f9e9ea94d4d58694f6ac647
---

# Scaling Kubernetes to 7,500 nodes

The article summarizes OpenAI's engineering experience scaling a single Kubernetes cluster to 7,500 nodes for large model training and rapid research iteration. Key measures include native pod networking, control plane isolation, EndpointSlices to reduce load, monitoring query fixes, GPU health checks, and team resource allocation. Because MPI tasks require all members ready, the team adopted co-scheduling, and notes remaining challenges in monitoring storage and external network traffic.

## Practical use

Offers a concrete case for troubleshooting control plane, monitoring, and scheduling bottlenecks in large GPU training clusters, especially for whole-node allocation and MPI workloads.

## Evidence and limitations

The experience comes from specific hardware, networking, and research workloads—typically one pod per node, little service traffic, and no topology-aware scheduling—so it does not directly generalize to ordinary production clusters.

[Source](https://openai.com/index/scaling-kubernetes-to-7500-nodes)
