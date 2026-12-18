# 深度学习基础设施：OpenAI 技术栈与 kubernetes-ec2-autoscaler 开源

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-08-29

博客介绍深度学习研究从快速小规模实验迭代到多 GPU、多天大型作业的流程，以及 OpenAI 当时的基础设施选型：Python/TensorFlow、自建 Titan X 服务器加 AWS 混合云、Terraform/Chef/Packer 配置管理，并以 GAN 小批量判别实验为例说明不同阶段的资源需求。官方开源了 kubernetes-ec2-autoscaler，一个针对批处理优化的 Kubernetes 扩缩管理器，可按集群资源需求直接调整 AWS Auto Scaling 组大小、终止前排空节点、支持多 Auto Scaling 组、GPU/内存资源和跨 AWS 区域溢出。

### 用途

想搭建自己的深度学习训练平台时，可参考其软件栈（Python、TensorFlow、Anaconda）、配置工具链（Terraform、Chef、Packer、VPN/NFS）与调度方案；也可直接试用其开源的 kubernetes-ec2-autoscaler 来按批作业需求管理 AWS 上的 Kubernetes 节点扩缩。

### 证据与限制

内容反映博客发布时的技术选型（如 Python 2.7、Theano、Titan X），工具版本和最佳实践已可能过时；扩缩器要求 worker 节点位于 AWS Auto Scaling 组中，且文中 AWS 容量仍有限，突发负载需备用区域。

[原文](https://openai.com/index/infrastructure-for-deep-learning)
