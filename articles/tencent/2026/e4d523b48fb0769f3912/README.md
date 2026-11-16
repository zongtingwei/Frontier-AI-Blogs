# Hyra：腾讯推出的通用自动研究智能体框架介绍页

[腾讯混元 博客索引](../../../../indexes/zh/tencent/README.md) · [按年份浏览](../../../../indexes/zh/tencent/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-21

腾讯混元介绍 Hyra，一个遵循 The Bitter Lesson 原则的轻量通用 scaffold，由维护经验库并生成灵感上下文的 Context Agent 和多个 Proposal Agent 组成异步生产者-消费者循环；无评估器任务可升级为双层循环让评估器与解法共同进化。博客介绍 Hyra-1.0 在 Recursive 公开设置的 NanoChat、NanoGPT Speedrun、SOL-ExecBench 三项基准上超越其报告结果（如 NanoChat 验证 BPB 0.9015），在 55 个公开数学问题中的 29 个刷新已知最优，并给出太阳黑子预测、15 参数加法 Transformer、量子比特路由、药物分子筛选、黑白棋 AI、3D 建模和编曲等示例。

### 用途

可用于了解自动化研究智能体的 scaffold 设计思路（经验库、灵感上下文、双层评估循环）及 reward hacking 需要评估器共同进化的经验；三项基准采用 Recursive 公开设置可直接对比复现，结果工件开源于其 GitHub 仓库。

### 证据与限制

内容为腾讯自报的官方介绍，基准结果为博客报告数值；药物候选仅是结合与成药性评分的早期模拟筛选，未经湿实验验证；多数科学发现和演示为初步结果，数学问题结果是已知最优构造而非证明。

[原文](https://hunyuan.tencent.com/hyra)
