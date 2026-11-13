# Scaling Kubernetes to 7,500 nodes

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-01-25

The article summarizes OpenAI's engineering experience scaling a single Kubernetes cluster to 7,500 nodes for large model training and rapid research iteration. Key measures include native pod networking, control plane isolation, EndpointSlices to reduce load, monitoring query fixes, GPU health checks, and team resource allocation. Because MPI tasks require all members ready, the team adopted co-scheduling, and notes remaining challenges in monitoring storage and external network traffic.

## Practical use

Offers a concrete case for troubleshooting control plane, monitoring, and scheduling bottlenecks in large GPU training clusters, especially for whole-node allocation and MPI workloads.

## Evidence and limitations

The experience comes from specific hardware, networking, and research workloads—typically one pod per node, little service traffic, and no topology-aware scheduling—so it does not directly generalize to ordinary production clusters.

[Source](https://openai.com/index/scaling-kubernetes-to-7500-nodes)
