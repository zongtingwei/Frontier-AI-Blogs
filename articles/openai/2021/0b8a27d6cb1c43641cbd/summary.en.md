---
article_id: 0b8a27d6cb1c43641cbd
source_content_hash: 40916ab087e9cba4be2cfe3fb4c63337323b3839ddbe5a01a89288d94a0313f8
source_summary_hash: bdb1454eca9dc68667641f020541cfead3f52ed2736c5098b509bf754708f00a
generated_at: '2026-11-24T06:04:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We’ve scaled Kubernetes clusters to 7,500 nodes, producing a scalable
  infrastructure
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:05:36+00:00'
  input_hash: 82a3ba15dc81464c78be217f0170773026d6970693a12f832821fae510439d42
---

# Scaling Kubernetes to 7,500 Nodes: OpenAI's Large-Scale Cluster Operations Experience

This post describes how OpenAI scaled a single Kubernetes cluster to 7,500 nodes for training models such as GPT-3, CLIP, and DALL-E. It covers switching to Azure's native pod networking with alias IP addressing, using iptables marks to track per-Namespace network usage, running API servers and etcd separately (up to 5 API servers and 5 etcd nodes in the largest cluster, with a single API server heap reaching 70GB), EndpointSlices reducing WATCH load by roughly 1000x, a Prometheus OOM fix and GOMAXPROCS=24 tuning, DCGM-based passive GPU health checks plus preflight tests, and scheduling approaches including a team-resource-manager, balloon deployments, and the Coscheduling plugin.

## Practical use

Provides concrete, reusable solutions for teams running very large Kubernetes clusters: network choices, control-plane scaling, monitoring tuning, GPU fault detection, and fair scheduling, all with implementation details and pitfalls.

## Evidence and limitations

The workload was machine learning training where each pod fills an entire node and relies on MPI, which differs greatly from typical company use cases. The solutions were based on the Azure environment and Kubernetes 1.17/1.18 era, and some issues (such as the Prometheus TSDB migration) remained unsolved at publication time.

[Source](https://openai.com/index/scaling-kubernetes-to-7500-nodes)
