# Scaling Kubernetes to 7,500 nodes

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-01-25

OpenAI describes scaling a single Kubernetes cluster to 7,500 nodes to support training of large models such as GPT-3, CLIP, and DALL·E plus smaller iterative research. Concrete measures include switching from Flannel to Azure VMSS native pod networking with a CNI plugin for host-level throughput, running API servers and etcd on dedicated nodes outside the cluster (up to 5 API servers plus 5 etcd instances), using EndpointSlices to cut Endpoints WATCH load 1000x, tracking per-Namespace network usage via iptables marks and iptables-exporter, passive GPU health checks with DCGM and dcgm-exporter plus preflight taint tests at startup and periodic active GPU tests via CronJob, team-based capacity allocation through a team-resource-manager with taints, balloon Deployments to prevent the autoscaler reclaiming idle nodes, and the Kubernetes 1.18 Coscheduling plugin to resolve gang scheduling deadlocks. At the time, a single API server reached up to 70GB heap memory at 7,500 nodes.

## Practical use

Offers reusable, concrete recipes for engineers operating large-scale Kubernetes clusters: network choices, API server/etcd topology, GPU health checking, team resource quotas, and gang scheduling, with taint, balloon, and Coscheduling steps that can be adopted directly.

## Evidence and limitations

The workload is unusual: most pods occupy entire nodes, Kubernetes load balancing is barely used, and communication runs MPI over pod IPs, and the blog explicitly notes the approach may not fit typical company scenarios. Unresolved issues include slow Prometheus TSDB compaction, long WAL replay, and pod network bandwidth shaping; the post reflects the state of things at that time.

[Source](https://openai.com/index/scaling-kubernetes-to-7500-nodes)
