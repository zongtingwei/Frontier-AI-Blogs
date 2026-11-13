# Scaling Kubernetes to 2,500 nodes

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-01-18

The article recounts failures OpenAI encountered while scaling a Kubernetes cluster on Azure beyond 2,500 nodes, including etcd latency and capacity limits, overly frequent monitoring polling, DNS hotspots, image pull blocking, and ARP cache exhaustion. The team improved stability via local SSDs, reduced polling frequency, isolating event storage, and adjusting scheduling and image configuration, and added large-scale deletion protection for autoscaling. The team reported the cluster had run roughly three months without incidents at the time.

## Practical use

Provides a concrete case from symptom localization to root-cause fixes, applicable to capacity planning, monitoring design, and failure containment in compute clusters.

## Evidence and limitations

The experience reflects the Kubernetes, Docker, and Azure environments of the time; some configuration examples are missing from the given text, and the performance and stability results cannot be directly generalized to other deployments.

[Source](https://openai.com/index/scaling-kubernetes-to-2500-nodes)
