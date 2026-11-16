# Qwen1.5-32B 发布：介于 14B 与 72B 之间的中等规模模型

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-04-02

博客介绍 Qwen1.5 系列新增的 Qwen1.5-32B 与 Qwen1.5-32B-Chat，架构与系列一致并引入 GQA，定位为兼顾性能与显存/推理成本的中间尺寸。官方评测显示基础模型 MMLU 73.4、GSM8K 77.4、MATH 36.1、BBH 66.8，弱于 72B 但在多数任务上超过 Llama2-34B 和 Mixtral-8x7B；Chat 版 MT-Bench 8.30，与 72B 的 8.61 差距较小。博客还报告 12 种语言的多语言评测（平均 56.91）和 32K 上下文的 Needle in a Haystack 测试。

### 用途

为受 72B 显存与推理成本限制、又需要超过 14B 能力（尤其 agent 场景）的用户提供折中选项；文中的 Base/Chat/多语言/长上下文数据可用于容量规划与模型替换对比。

### 证据与限制

分数为官方自报，与同规模及更大模型的对比基于其指定评测设置；长上下文仅报告 Needle in a Haystack 一项；部署和微调用法需参考 Qwen1.5 主博客。

[原文](https://qwenlm.github.io/blog/qwen1.5-32b)
