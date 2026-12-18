---
article_id: 5eec2d002d2e97f5261d
source_content_hash: 8f108c4e07326c23eec02493a47fb8dbcee4f39bc35a5044750d51ffb2b85b58
generated_at: '2026-12-18T01:57:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8f108c4e07326c23eec0
source_anchor: the quality of a group’s infrastructure is a multiplier on progress
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:45+00:00'
  source_content_hash: 8f108c4e07326c23eec02493a47fb8dbcee4f39bc35a5044750d51ffb2b85b58
  reading_scope: full_text
---

# 深度学习基础设施：OpenAI 技术栈与 kubernetes-ec2-autoscaler 开源

博客介绍深度学习研究从快速小规模实验迭代到多 GPU、多天大型作业的流程，以及 OpenAI 当时的基础设施选型：Python/TensorFlow、自建 Titan X 服务器加 AWS 混合云、Terraform/Chef/Packer 配置管理，并以 GAN 小批量判别实验为例说明不同阶段的资源需求。官方开源了 kubernetes-ec2-autoscaler，一个针对批处理优化的 Kubernetes 扩缩管理器，可按集群资源需求直接调整 AWS Auto Scaling 组大小、终止前排空节点、支持多 Auto Scaling 组、GPU/内存资源和跨 AWS 区域溢出。

**阅读价值：**想搭建自己的深度学习训练平台时，可参考其软件栈（Python、TensorFlow、Anaconda）、配置工具链（Terraform、Chef、Packer、VPN/NFS）与调度方案；也可直接试用其开源的 kubernetes-ec2-autoscaler 来按批作业需求管理 AWS 上的 Kubernetes 节点扩缩。

**证据与限制：**内容反映博客发布时的技术选型（如 Python 2.7、Theano、Titan X），工具版本和最佳实践已可能过时；扩缩器要求 worker 节点位于 AWS Auto Scaling 组中，且文中 AWS 容量仍有限，突发负载需备用区域。

[原文](https://openai.com/index/infrastructure-for-deep-learning)
