# Claude Fable 5.1 与 Mythos 5.1：能力、科研应用及安全机制更新

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍采用同一底层模型、但安全限制和访问范围不同的 Claude Fable 5.1 与 Mythos 5.1，并报告编程、知识工作和科研评测提升。科研案例包括经外部机构实验验证的蛋白结合体设计、金星高程重建，以及七个生物模型的 GPU 加速。文章同时说明缓存读取降价、企业自管数据的 EFS 方案和专业可信访问计划；官方预计典型按令牌计费工作负载成本较 Fable 5 降低约25%。

### 用途

可用于比较模型能力、缓存成本与访问约束，并为科研工具调用、计算优化和企业数据治理提供设计参考。

### 证据与限制

评测包含安全机制干预及其他模型接替，部分任务版本不可与旧成绩直接比较；蛋白结合实验不等于药物疗效，GPU 成本节约属于估算。安全审计对长上下文、多智能体等场景覆盖有限，访问和上线安排均为当时状态。

[原文](https://www.anthropic.com/claude-fable-and-mythos-5-1)
