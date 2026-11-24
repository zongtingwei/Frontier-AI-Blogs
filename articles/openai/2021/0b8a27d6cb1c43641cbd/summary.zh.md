---
article_id: 0b8a27d6cb1c43641cbd
source_content_hash: 40916ab087e9cba4be2cfe3fb4c63337323b3839ddbe5a01a89288d94a0313f8
generated_at: '2026-11-24T06:04:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 40916ab087e9cba4be2c
source_anchor: We’ve scaled Kubernetes clusters to 7,500 nodes, producing a scalable
  infrastructure
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:04:08+00:00'
  source_content_hash: 40916ab087e9cba4be2cfe3fb4c63337323b3839ddbe5a01a89288d94a0313f8
  reading_scope: full_text
---

# Scaling Kubernetes to 7,500 nodes：OpenAI 大规模集群运维经验

博客介绍 OpenAI 当时将单个 Kubernetes 集群扩展到 7,500 个节点、用于 GPT-3、CLIP、DALL·E 等模型训练的经验。内容涵盖切换到 Azure 原生 pod 网络与 alias IP 寻址、用 iptables 标记跟踪每 Namespace 网络用量、API Server 与 etcd 独立部署（最大集群 5 个 API server 和 5 个 etcd 节点，单个 API Server 堆内存可达 70GB）、EndpointSlices 将 WATCH 负载降低约 1000 倍、Prometheus OOM 修复与 GOMAXPROCS=24 优化、基于 DCGM 的被动 GPU 健康检查与 preflight 测试，以及 team-resource-manager、balloon Deployment 和 Coscheduling 插件等调度方案。

**阅读价值：**为运维超大规模 Kubernetes 集群的团队提供具体方案参考：网络选型、控制面扩容、监控调优、GPU 故障检测和公平调度，均可按场景借鉴其实现细节和踩坑记录。

**证据与限制：**工作负载是单 pod 占满整节点、依赖 MPI 的机器学习训练，与一般公司场景差异大；文中方案基于当时 Azure 环境与 Kubernetes 1.17/1.18 时代的版本，部分问题（如 Prometheus TSDB 迁移）在博客发布时尚未解决。

[原文](https://openai.com/index/scaling-kubernetes-to-7500-nodes)
