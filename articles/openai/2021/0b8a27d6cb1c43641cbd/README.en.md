# Scaling Kubernetes to 7,500 Nodes: OpenAI's Large-Scale Cluster Operations Experience

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-01-25

This post describes how OpenAI scaled a single Kubernetes cluster to 7,500 nodes for training models such as GPT-3, CLIP, and DALL-E. It covers switching to Azure's native pod networking with alias IP addressing, using iptables marks to track per-Namespace network usage, running API servers and etcd separately (up to 5 API servers and 5 etcd nodes in the largest cluster, with a single API server heap reaching 70GB), EndpointSlices reducing WATCH load by roughly 1000x, a Prometheus OOM fix and GOMAXPROCS=24 tuning, DCGM-based passive GPU health checks plus preflight tests, and scheduling approaches including a team-resource-manager, balloon deployments, and the Coscheduling plugin.

## Practical use

Provides concrete, reusable solutions for teams running very large Kubernetes clusters: network choices, control-plane scaling, monitoring tuning, GPU fault detection, and fair scheduling, all with implementation details and pitfalls.

## Evidence and limitations

The workload was machine learning training where each pod fills an entire node and relies on MPI, which differs greatly from typical company use cases. The solutions were based on the Azure environment and Kubernetes 1.17/1.18 era, and some issues (such as the Prometheus TSDB migration) remained unsolved at publication time.

[Source](https://openai.com/index/scaling-kubernetes-to-7500-nodes)
