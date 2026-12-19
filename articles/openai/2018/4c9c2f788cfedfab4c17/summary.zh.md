---
article_id: 4c9c2f788cfedfab4c17
source_content_hash: fa1ac9b1aa3ece7ed2c253d3721bba6ec8e61419220faf7e6811d7b26851c646
generated_at: '2026-12-19T06:33:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fa1ac9b1aa3ece7ed2c2
source_anchor: many system components caused breakages, including etcd, the Kube masters,
  Docker image pulls, network, KubeDNS
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:38+00:00'
  source_content_hash: fa1ac9b1aa3ece7ed2c253d3721bba6ec8e61419220faf7e6811d7b26851c646
  reading_scope: full_text
---

# 将 Kubernetes 扩展到 2,500 节点

博客介绍 OpenAI 在 Azure 上用 D15v2 和 NC24 VM 将 Kubernetes 集群扩展到超过 2,500 节点，并总结了 etcd、Kube master、Docker 镜像拉取、网络与 ARP 缓存等组件的故障及解决办法。主要措施包括：将 etcd 目录移至本地 SSD 使写延迟从 2ms 降到 200us，限制监控进程对 apiserver 的 LIST 调用，用 --etcd-servers-overrides 把 Events 存入独立 etcd 集群，调大 --quota-backend-bytes 并给 autoscaler 增加 50% 终止上限检查，为 KubeDNS 加反亲和规则，关闭 --serialize-image-pulls 并预加载镜像，对 pod 使用 hostNetwork 绕过 Flannel 的约 2Gbit/s 吞吐限制，以及调整 /etc/sysctl.conf 中的 ARP 缓存参数。当时集群已约 3 个月无事故。

**阅读价值：**为运维大规模 Kubernetes 集群提供具体的问题定位路径和可复用的配置方案，如 etcd 本地盘、独立 Events 集群、镜像预加载和 ARP sysctl 调优，可直接借鉴于类似规模的部署。

**证据与限制：**结论基于 OpenAI 当时在 Azure（D15v2/NC24 VM）上的深度学习批处理负载，运行版本为 1.8.4，部分问题（如监控 agent 的过度轮询）已有修复；方案属于当时环境下的经验，其他环境需自行验证。

[原文](https://openai.com/index/scaling-kubernetes-to-2500-nodes)
