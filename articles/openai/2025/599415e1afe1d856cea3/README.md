# Factory 用 OpenAI 推理模型构建软件开发指挥中心

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-03-06

博客介绍 Factory 平台在软件开发流程中嵌入 OpenAI o1、o3-mini 和 GPT-4o，按任务特点分配模型：代码库探索和 bug 分诊用响应更快的 o3-mini，架构规划用推理更强的 o1，代码生成与审查混合使用多模型并借助 predicted outputs 降低约 50% 延迟。官方报告称功能开发周期提速 2–4 倍，上下文切换时间减少 60%，每名开发者每周节省 10 小时以上。平台还正试验对 o3-mini 进行强化微调用于代码重排序。

### 用途

为选择适合各开发阶段（探索、分诊、规划、执行）的模型及其速度与推理能力权衡提供参考，并展示按任务切换模型的工程实践。

### 证据与限制

效率提升数据为 Factory 官方自报，未经独立验证；博客为厂商案例介绍，未披露具体评测方法。

[原文](https://openai.com/index/factory)
