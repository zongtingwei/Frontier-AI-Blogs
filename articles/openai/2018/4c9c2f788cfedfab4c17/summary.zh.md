---
article_id: 4c9c2f788cfedfab4c17
source_content_hash: 52a4ca4e183f45b1fac7edd8559d7afd7cb25d747a74c36216737c94d69129f9
generated_at: '2026-11-13T07:52:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c4ae0a508125d
source_anchor: We felt it’d be helpful to share the specific issues we ran into, and
  how we solved them.
validation: schema, Chinese text, exact source anchor, source version
---

# 将 Kubernetes 扩展至 2,500 个节点

文章回顾 OpenAI 将 Azure 上的 Kubernetes 集群扩展至超过 2,500 个节点时遇到的故障，包括 etcd 延迟与容量限制、监控轮询过密、DNS 热点、镜像拉取阻塞及 ARP 缓存耗尽。团队通过本地 SSD、降低轮询频率、隔离事件存储、调整调度与镜像配置等措施改善稳定性，并为自动缩容加入大规模删除保护。官方报告当时集群已约三个月未发生事故。

**阅读价值：**提供从症状定位到根因修复的具体案例，可用于研究计算集群的容量规划、监控设计与故障防扩散方案。

**证据与限制：**经验对应当时的 Kubernetes、Docker 与 Azure 环境；部分配置示例在所给正文中缺失，性能与稳定性结果不能直接推广到其他部署。

[原文](https://openai.com/index/scaling-kubernetes-to-2500-nodes)
