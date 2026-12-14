# Claude 自主形式化费马大定理：11天完成首个完整 Lean 计算机验证证明

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-04

Anthropic 报告称，Claude 在约11天内基本自主完成了费马大定理（FLT）的首个端到端计算机验证证明，写下约1300万行 Lean 代码并证明了30300个定理（最终使用29500个），证明沿用了 Darmon、Diamond 和 Taylor 对 Wiles 证明的简化版本。多智能体协作曾一度失败，改用 Prove2Me 平台维护定理陈述的有向无环图（DAG）、加速 Lean 编译并支持定理检索复用后才完成。消耗约60亿输出 token，证明仅依赖 Lean 的三条标准公理，并通过 comparator 确认与 Mathlib 中 FLT 陈述一致。

### 用途

了解大规模 AI 自动形式化数学证明的工程实现方式（多智能体协作、DAG 任务管理、编译优化），可作为数学形式化项目的参考架构；完整证明已在 GitHub 开放，可用于研究 Lean 证明结构。

### 证据与限制

此为官方自报结果，证明正确性依赖 Lean 检查而非独立评审；未验证实验条件细节，人类输入仅限于少量高层指令为博客方描述。所述能力不代表所有数学定理均可如此快速形式化，硬体定理验证的普适性仍属推测。

[原文](https://www.anthropic.com/research/formalizing-fermats-last-theorem)
