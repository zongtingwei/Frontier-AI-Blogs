---
article_id: 0b8a27d6cb1c43641cbd
source_content_hash: 73912bf77066115761ce0454df1d3d6e1cf60611b51ab5c34d08ae82e9a764fb
source_summary_hash: ec6a1b0327831607c882c4bd1da1848a8b1ae2f6ccaf9134c47c0e4fd0f70d0e
generated_at: '2026-12-19T06:35:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We’ve scaled Kubernetes clusters to 7,500 nodes, producing a scalable
  infrastructure for large models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:36:59+00:00'
  input_hash: 4e21e5367c4af6184a18931ca5a5bc4ad4d9420999f892340ed037685c4d72f9
---

# Scaling Kubernetes to 7,500 nodes

OpenAI describes scaling a single Kubernetes cluster to 7,500 nodes to support training of large models such as GPT-3, CLIP, and DALL·E plus smaller iterative research. Concrete measures include switching from Flannel to Azure VMSS native pod networking with a CNI plugin for host-level throughput, running API servers and etcd on dedicated nodes outside the cluster (up to 5 API servers plus 5 etcd instances), using EndpointSlices to cut Endpoints WATCH load 1000x, tracking per-Namespace network usage via iptables marks and iptables-exporter, passive GPU health checks with DCGM and dcgm-exporter plus preflight taint tests at startup and periodic active GPU tests via CronJob, team-based capacity allocation through a team-resource-manager with taints, balloon Deployments to prevent the autoscaler reclaiming idle nodes, and the Kubernetes 1.18 Coscheduling plugin to resolve gang scheduling deadlocks. At the time, a single API server reached up to 70GB heap memory at 7,500 nodes.

## Practical use

Offers reusable, concrete recipes for engineers operating large-scale Kubernetes clusters: network choices, API server/etcd topology, GPU health checking, team resource quotas, and gang scheduling, with taint, balloon, and Coscheduling steps that can be adopted directly.

## Evidence and limitations

The workload is unusual: most pods occupy entire nodes, Kubernetes load balancing is barely used, and communication runs MPI over pod IPs, and the blog explicitly notes the approach may not fit typical company scenarios. Unresolved issues include slow Prometheus TSDB compaction, long WAL replay, and pod network bandwidth shaping; the post reflects the state of things at that time.

[Source](https://openai.com/index/scaling-kubernetes-to-7500-nodes)
