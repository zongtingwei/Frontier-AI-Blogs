---
article_id: 4c9c2f788cfedfab4c17
source_content_hash: fa1ac9b1aa3ece7ed2c253d3721bba6ec8e61419220faf7e6811d7b26851c646
source_summary_hash: 077c6124a54e93706fbfb916bcfa3185a3baa6f96c1156a62378dba7b6d78b0e
generated_at: '2026-12-19T06:35:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: many system components caused breakages, including etcd, the Kube masters,
  Docker image pulls, network, KubeDNS
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:36:59+00:00'
  input_hash: c59ba991c5ab3e2e3a8f53c55a6975dbd44201f1e578915dadca19927828ba4b
---

# Scaling Kubernetes to 2,500 nodes

The post describes how OpenAI scaled a Kubernetes cluster on Azure beyond 2,500 nodes using D15v2 and NC24 VMs, summarizing failures in etcd, Kube masters, Docker image pulls, networking, and ARP caching, along with fixes. Key measures included moving etcd to a local SSD (write latency from 2ms to 200us), limiting monitoring agents' LIST calls to the apiserver, storing Events in a separate etcd cluster via --etcd-servers-overrides, increasing --quota-backend-bytes, adding a 50% termination-cap check to the autoscaler, adding anti-affinity rules for KubeDNS, disabling --serialize-image-pulls with preloaded images, using hostNetwork for pods to bypass Flannel's roughly 2Gbit/s throughput limit, and tuning ARP cache parameters in /etc/sysctl.conf. At the time, the cluster had run about 3 months without incidents.

## Practical use

Provides concrete troubleshooting paths and reusable configuration patterns for operating large Kubernetes clusters, such as local-disk etcd, a dedicated Events cluster, image preloading, and ARP sysctl tuning, directly applicable to similarly sized deployments.

## Evidence and limitations

Findings are based on OpenAI's deep-learning batch workloads on Azure (D15v2/NC24 VMs) running Kubernetes 1.8.4; some issues, such as over-polling by monitoring agents, have since been fixed. The fixes reflect that era's environment and need revalidation elsewhere.

[Source](https://openai.com/index/scaling-kubernetes-to-2500-nodes)
