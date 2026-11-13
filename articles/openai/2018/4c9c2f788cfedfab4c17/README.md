# 将 Kubernetes 扩展至 2,500 个节点

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-01-18

文章回顾 OpenAI 将 Azure 上的 Kubernetes 集群扩展至超过 2,500 个节点时遇到的故障，包括 etcd 延迟与容量限制、监控轮询过密、DNS 热点、镜像拉取阻塞及 ARP 缓存耗尽。团队通过本地 SSD、降低轮询频率、隔离事件存储、调整调度与镜像配置等措施改善稳定性，并为自动缩容加入大规模删除保护。官方报告当时集群已约三个月未发生事故。

### 用途

提供从症状定位到根因修复的具体案例，可用于研究计算集群的容量规划、监控设计与故障防扩散方案。

### 证据与限制

经验对应当时的 Kubernetes、Docker 与 Azure 环境；部分配置示例在所给正文中缺失，性能与稳定性结果不能直接推广到其他部署。

[原文](https://openai.com/index/scaling-kubernetes-to-2500-nodes)
