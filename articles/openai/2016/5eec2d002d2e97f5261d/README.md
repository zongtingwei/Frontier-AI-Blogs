# 支撑深度学习研究的基础设施

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-08-29

文章以 GAN 从小规模原型扩展到 ImageNet 的经历，说明研究基础设施需要同时支持快速交互实验、模型检查，以及多 GPU 长任务和实验记录。文章介绍当时结合自有服务器与 AWS 的混合部署、容器化 Kubernetes 调度，并发布面向批处理的 kubernetes-ec2-autoscaler，根据资源需求扩缩容、终止前排空节点，并在容量不足时转向备用区域。

### 用途

可参考其兼顾探索效率与规模化训练的设计取舍，以及按任务资源请求扩容、保护运行中作业的调度思路。

### 证据与限制

这是当时的工程实践，工具版本与部署方式不代表当前推荐配置；未提供基础设施收益的对照评测，ImageNet 扩展结果也未达到作者预期。

[原文](https://openai.com/index/infrastructure-for-deep-learning)
