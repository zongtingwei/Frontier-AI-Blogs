# Scaling Kubernetes to 2,500 nodes

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-01-18

The post describes how OpenAI scaled a Kubernetes cluster on Azure beyond 2,500 nodes using D15v2 and NC24 VMs, summarizing failures in etcd, Kube masters, Docker image pulls, networking, and ARP caching, along with fixes. Key measures included moving etcd to a local SSD (write latency from 2ms to 200us), limiting monitoring agents' LIST calls to the apiserver, storing Events in a separate etcd cluster via --etcd-servers-overrides, increasing --quota-backend-bytes, adding a 50% termination-cap check to the autoscaler, adding anti-affinity rules for KubeDNS, disabling --serialize-image-pulls with preloaded images, using hostNetwork for pods to bypass Flannel's roughly 2Gbit/s throughput limit, and tuning ARP cache parameters in /etc/sysctl.conf. At the time, the cluster had run about 3 months without incidents.

## Practical use

Provides concrete troubleshooting paths and reusable configuration patterns for operating large Kubernetes clusters, such as local-disk etcd, a dedicated Events cluster, image preloading, and ARP sysctl tuning, directly applicable to similarly sized deployments.

## Evidence and limitations

Findings are based on OpenAI's deep-learning batch workloads on Azure (D15v2/NC24 VMs) running Kubernetes 1.8.4; some issues, such as over-polling by monitoring agents, have since been fixed. The fixes reflect that era's environment and need revalidation elsewhere.

[Source](https://openai.com/index/scaling-kubernetes-to-2500-nodes)
